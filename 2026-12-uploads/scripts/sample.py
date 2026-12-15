#!/usr/bin/env python3
"""Record what Chrome sends over the network, every 0.5 seconds, until stopped.

Two sources each sample:
- macOS `nettop` for Chrome's network-service process (every tab, worker and service worker goes through it): bytes
  sent per open connection ("flows"). The run's total is the sum over these connections. (The process's own total
  drops when connections close, so it is not used.) Sampled every 0.5 s; only bytes a connection sends in its last
  half second before closing can be missed, which is small next to a file upload.
- `netstat -ib` on the default interface ("if_out"): everything the Mac sent. Kept for reference only: the browser
  tool that hands the test file to Chrome sends the file through the Claude app, which this counter also sees.
Each line of the output (JSONL) is one sample:
  {"t": unix seconds, "if_out": ..., "pid": ..., "flows": {"proto local<->remote": [in, out]}}
Usage: sample.py runs/<name>/net.jsonl   (Ctrl-C or kill to stop)
"""
import json, subprocess, sys, time

IFACE = subprocess.run(['route', 'get', 'default'], capture_output=True, text=True).stdout.split('interface:')[1].split()[0]

def iface_out():
    for line in subprocess.run(['netstat', '-ibn', '-I', IFACE], capture_output=True, text=True).stdout.splitlines()[1:]:
        cols = line.split()
        if cols and cols[0] == IFACE and cols[2].startswith('<Link'):
            return int(cols[-2])
    return None

def network_pid():
    out = subprocess.run(['pgrep', '-f', 'Google Chrome Helper.*NetworkService'], capture_output=True, text=True).stdout.split()
    return out[0] if out else None

path = sys.argv[1]
with open(path, 'a') as f:
    while True:
        t = time.time()
        pid = network_pid()
        ifo = iface_out()
        if pid:
            res = subprocess.run(['nettop', '-p', pid, '-L', '1', '-x', '-n', '-J', 'bytes_in,bytes_out'], capture_output=True, text=True).stdout
            rec = {'t': round(t, 3), 'if_out': ifo, 'pid': pid, 'flows': {}}
            for line in res.splitlines()[1:]:
                parts = line.rstrip(',').split(',')
                if len(parts) != 3:
                    continue
                name, bin_, bout = parts
                if name.startswith('Google Chrome'):
                    rec['in'], rec['out'] = int(bin_), int(bout)
                else:
                    rec['flows'][name] = [int(bin_), int(bout)]
            f.write(json.dumps(rec) + '\n'); f.flush()
        time.sleep(max(0, 0.5 - (time.time() - t)))
