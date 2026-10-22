"""Word-level diff of a tool's transcript against the NASA reference.
Usage: python3 -I score.py reference.txt results/<tool>.txt
Prints substitutions / deletions / insertions so each one can be judged by hand."""
import re, sys

SAME = {"wanna": "want to", "gonna": "going to", "fifty-nine": "59", "fifty nine": "59",
        "two hundred fifty": "250", "two hundred and fifty": "250",
        "seventeen thousand five hundred": "17500", "17,500": "17500", "17.500": "17500",
        "ok": "okay"}

def words(text):
    t = text.lower()
    t = re.sub(r"\[[^\]]*\]", " ", t)          # [music]
    t = t.replace("’", "'").replace("--", " ").replace("—", " ").replace("–", " ")
    t = re.sub(r"(\d),(\d)", r"\1\2", t)
    for a, b in SAME.items():
        t = re.sub(r"\b" + re.escape(a) + r"\b", b, t)
    t = re.sub(r"[^a-z0-9' ]+", " ", t)
    return [w.strip("'") for w in t.split() if w.strip("'")]

def align(ref, hyp):
    n, m = len(ref), len(hyp)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): d[i][0] = i
    for j in range(m + 1): d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (ref[i-1] != hyp[j-1]))
    ops, i, j = [], n, m
    while i or j:
        if i and j and d[i][j] == d[i-1][j-1] + (ref[i-1] != hyp[j-1]):
            if ref[i-1] != hyp[j-1]: ops.append(("SUB", i-1, ref[i-1], hyp[j-1]))
            i, j = i-1, j-1
        elif i and d[i][j] == d[i-1][j] + 1:
            ops.append(("DEL", i-1, ref[i-1], "")); i -= 1
        else:
            ops.append(("INS", i, "", hyp[j-1])); j -= 1
    return d[n][m], ops[::-1]

ref = words(open(sys.argv[1]).read())
hyp = words(open(sys.argv[2]).read())
dist, ops = align(ref, hyp)
print(f"ref words {len(ref)}, tool words {len(hyp)}, edits {dist}, WER {dist/len(ref):.1%}")
for op, i, a, b in ops:
    ctx = " ".join(ref[max(0, i-3):i+4])
    print(f"  {op:3} '{a}' -> '{b}'   … {ctx} …")
