from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

ce = defaultdict(set)
s = 0
for l in lines:
    c, _, nss = l.partition('-')
    c = int(c)
    ns = [int(n) for n in nss.split(',')]
    for n in ns:
        ce[n].add(c)
        ce[c].add(n)

    s += len(l)

oce = ce

depth = {}
dsh = {}
d = 0
while True:
    oc = {}
    for c in ce:
        # print(c, ce[c])
        oc[c] = len(ce[c])

    ins = set()
    for c, l in oc.items():
        if l == 4:
            # print(c, l)
            ins.add(c)
        else:
            depth[c] = d
            dsh[c] = d, l

    nce = defaultdict(set)
    for c in ce:
        if c not in ins: continue
        ns = ce[c]
        nce[c] = set()
        for n in ns:
            if n not in ins: continue
            nce[n].add(c)
            nce[c].add(n)

    if len(nce) <= 1:
        core = list(nce)[0]
        depth[core] = d+1
        dsh[core] = d+1, 4
        print(core)
        break

    d += 1
    ce = nce

dcoords = {}
at = {}

ce = oce
def profile(c):
    p = list()
    for n in ce[c]:
        p.append(depth[n])

    d, sh = dsh[c]
    print(f"P: {c:4} --", d, sh, dcoords.get(c), list(sorted(p)), )

nd = defaultdict(set)
ndsh = defaultdict(set)
for n, d in depth.items():
    nd[d].add(n)
    _, sh = dsh[n]
    ndsh[d, sh].add(n)

corners = ndsh[0, 2]
print(corners)

tl0 = list(sorted(corners))[0]
tlr0 = list(sorted(ce[tl0]))[0]
# tld = list(sorted(ce[tl]))[1]
# print(f'{tl=}')
# print(f'{tlr=}')
# print(f'{tld=}')

dcoords[tl0] = 0, 0
dcoords[tlr0] = 0, 1
# dcoords[tld] = 1, 0
at[0,0] = tl0
at[0,1] = tlr0
# at[1,0] = tld

# profile(tl)
# profile(tlr)
# profile(tld)

# for d, ns in nd.items():
#     print(d)
#     if d > 0: break
#     for n in ns:
#         _, sh = dsh[n]
#         if sh == 2:
#             print(n)

# pprint(nd)

def ray(fromc, toc, phase):
    if phase == 0:
        np = 1
    else:
        np = phase

    # print("r", fromc, toc, phase, np)
    other = None

    # find next in ring
    ns = ce[toc]
    for n in ns:
        if depth[n] != depth[toc]:
            continue
        if n == fromc:
            continue
        other = n
    # print(" ..", other)

    c1y, c1x = dcoords[fromc]
    c2y, c2x = dcoords[toc]
    dy = c2y - c1y
    dx = c2x - c1x

    c3y, c3x = None, None

    # am i corner
    _, sh = dsh[toc]
    # print(f"{phase=}")
    if sh == 2 and phase == 1:
        # rot clockwise
        c3y = c2y + dx
        c3x = c2x - dy
        # print(f"{fromc, toc}, to {other} rotcw {c3y} {c3x} (bing)")
    else:
        # straight
        c3y = c2y + dy
        c3x = c2x + dx
        # print(f"{fromc, toc} to {other} straight {c3y} {c3x}")

    if dcoords.get(other):
        return

    dcoords[other] = c3y, c3x
    at[c3y,c3x] = other
    ray(toc, other, np)

def minecraft(y, x):
    ctl = y, x
    ctlr = y, x+1
    ctld = y+1, x

    tl = at[ctl]
    tlr = at[ctlr]
    tld = at[ctld]

    rn = ce[tlr]
    dn = ce[tld]

    # print(rn, dn)
    mc = list(set(rn).intersection(set(dn)).difference(set([tl])))[0]

    dcoords[mc] = y+1, x+1
    at[y+1,x+1] = mc

    return mc

for d in nd:
    if d == 0:
        ray(tl0, tlr0, 0)
    else:
        tl = minecraft(d-1, d-1)
        tlr = minecraft(d-1, d)
        ray(tl, tlr, 0)

coords = {}
coords[1] = 47,30
coords[2] = 29,59
coords[3] = 56,35


for c, (y ,x) in dcoords.items():
    if c in coords:
        print (c, y, x, coords[c])
        print(y - coords[c][0])
        print(x - coords[c][1])
y, x = dcoords[2026]
print(y+20, x+26)

