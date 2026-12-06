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
        print(list(nce)[0])
        break

    ce = nce
