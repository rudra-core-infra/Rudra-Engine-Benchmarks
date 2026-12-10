import sys
def verify(g, s):
    c, n = None, set()
    for l in open(s):
        l = l.strip()
        if l.startswith("# Objective value ="): c = float(l.split("=")[1])
        elif l and not l.startswith("#"): n.add(int(l.split()[0].replace("x_","").replace("x#","")))
    v, e = 0, 0
    for i, l in enumerate(open(g)):
        p = l.split()
        if not p or p[0] in ("c", "p") or (i == 0 and len(p) == 3 and not g.endswith(".gph")): continue
        u, w = (int(p[1]), int(p[2])) if p[0] == "e" else (int(p[0])+1, int(p[1])+1)
        if u != w: e += 1; v += (u in n and w in n)
    assert v == 0 and (c is None or abs(c - len(n)) < 1e-9)
    print(f"PASS: {s} | obj={len(n)} | edges={e} | violations=0")
verify(sys.argv[1], sys.argv[2])
