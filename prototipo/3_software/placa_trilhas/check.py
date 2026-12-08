from layout import *
from collections import defaultdict
par = {}
def f(x):
    par.setdefault(x, x)
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
def u(a, b): par[f(a)] = f(b)
cuts = set(CUT)
for c in range(1, NC + 1):
    for r in range(1, NR):
        if (c, r) in cuts or (c, r + 1) in cuts: continue
        u((c, r), (c, r + 1))
for c1, l1, c2, l2, t in L: u((c1, l1), (c2, l2))
for c, a, b in REF:
    for r in range(a, b): u((c, r), (c, r + 1))
used = defaultdict(list); netpins = defaultdict(list); err = []
for comp in C:
    for (c, r, n, p) in comp["pins"]:
        used[(c, r)].append(comp["name"]); netpins[n].append((c, r, comp["name"] + ":" + p))
for c1, l1, c2, l2, t in L:
    used[(c1, l1)].append("fio"); used[(c2, l2)].append("fio")
for c, r, lab, n, th in EXT:
    used[(c, r)].append("ext"); netpins[n].append((c, r, "EXT:" + lab))
for h, v in used.items():
    if len(v) > 1: err.append(f"furo {h} usado por {v}")
    if h in cuts: err.append(f"furo {h} cortado mas usado por {v}")
    if not (1 <= h[0] <= NC and 1 <= h[1] <= NR): err.append(f"fora da placa {h} {v}")
for c, a, b in REF:
    for r in range(a, b + 1):
        if (c, r) in cuts: err.append(f"reforço passa por corte {(c, r)}")
root = {}
for n, ps in netpins.items():
    rs = {f((c, r)) for c, r, _ in ps}
    if len(rs) > 1: err.append(f"net {n} partida: " + str([(p[2], f((p[0], p[1]))) for p in ps]))
    for x in rs:
        if x in root and root[x] != n: err.append(f"curto entre {n} e {root[x]}")
        root[x] = n
print("\n".join(err) if err else "OK: todas as ligações conferem")
