#!/usr/bin/env python3
"""Bytes Chrome sent between the marked steps of one run.

analyze.py runs/<name> [--json]
For each step (mark → next mark) prints what Chrome sent (sum over its connections) and the remote addresses it sent
more than 50 KB to. Traffic of the extension that drives the test (Anthropic's network) is left out of the total
and shown on its own. "mac" is the whole machine's interface counter, for reference only (see sample.py). Flows that start inside a step count from 0; a flow's bytes are taken from the last sample it
was seen in, so a connection that closes mid-step still counts. TLS/HTTP overhead is included (a few % on top).
"""
import ipaddress, json, socket, sys
from collections import defaultdict

run = sys.argv[1]
samples = [json.loads(l) for l in open(f'{run}/net.jsonl') if l.strip()]
marks = [json.loads(l) for l in open(f'{run}/marks.jsonl') if l.strip()]
samples = [s for s in samples if 'flows' in s]

# The browser extension that drives the test (Claude in Chrome) talks to Anthropic from inside Chrome; not the site's.
TOOL_NETS = [ipaddress.ip_network('160.79.104.0/21')]

def is_tool(ip):
    try:
        return any(ipaddress.ip_address(ip) in n for n in TOOL_NETS)
    except ValueError:
        return False

def window(t0, t1):
    inside = [s for s in samples if t0 <= s['t'] <= t1]
    before = [s for s in samples if s['t'] < t0]
    if not inside:
        return None
    base = before[-1] if before else inside[0]
    mac = inside[-1]['if_out'] - base['if_out'] if inside[-1].get('if_out') and base.get('if_out') else None
    first_seen, last_seen = {}, {}
    for s in [base] + inside:
        for k, (bi, bo) in s['flows'].items():
            first_seen.setdefault(k, bo if s is base else 0)
            last_seen[k] = bo
    per_remote = defaultdict(int)
    for k, bo in last_seen.items():
        d = bo - first_seen[k]
        if d > 0:
            remote = k.split('<->')[-1].rsplit(':', 1)[0].strip('[]')
            per_remote[remote] += d
    tool = sum(n for ip, n in per_remote.items() if is_tool(ip))
    site = {ip: n for ip, n in per_remote.items() if not is_tool(ip)}
    return sum(site.values()), tool, mac, sorted(site.items(), key=lambda x: -x[1])

def host(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except Exception:
        return ''

out = []
for a, b in zip(marks, marks[1:]):
    w = window(a['t'], b['t'])
    if not w:
        continue
    total, tool, mac, remotes = w
    big = [(ip, n, host(ip)) for ip, n in remotes if n > 50_000]
    out.append({'from': a['event'], 'to': b['event'], 'seconds': round(b['t'] - a['t'], 1), 'sent_bytes': total, 'test_tool_bytes': tool, 'mac_bytes': mac,
                'remotes': [{'ip': ip, 'bytes': n, 'rdns': h} for ip, n, h in big]})
if '--json' in sys.argv:
    print(json.dumps(out, indent=1))
else:
    for o in out:
        mb = f"{o['sent_bytes']/1e6:.2f} MB" if o['sent_bytes'] is not None else '?'
        mac = '?' if o['mac_bytes'] is None else f"{o['mac_bytes']/1e6:.2f}"
        print(f"{o['from']} → {o['to']} ({o['seconds']} s): Chrome sent {mb}  (+ test tool {o['test_tool_bytes']/1e6:.2f}; whole Mac {mac} MB)")
        for r in o['remotes']:
            print(f"    {r['bytes']/1e6:7.2f} MB  {r['ip']}  {r['rdns']}")
