from lib import *
# import networkx as nx
sys.setrecursionlimit(2999)

lines = inputlines()
glines = iter(lines)
regions = []
more = True
while more:
    region = []
    for l in glines:
        if l == "":
            break
        region.append(l)
    else:
        more = False
    regions.append(region)

import random

nd4a = list(nd4a)
rdist = []
def solr(rn):
    rows, cols, mp, rmp = readmp(regions[rn])
    rdist.append({})

    gol = rmp['S']
    n = 0
    bs = set()
    gs = set()
    for b in rmp['@']:
        bs.add(b)
    for g in rmp['S']:
        gs.add(g)


    # sdist = {}
    # sgold = {}
    # for g in gs:
    #     nf = set()
    #     nf.add((g, 0))
    #     while nf:
    #         f = nf
    #         nf = set()
    #         while f:
    #             p, d = f.pop()
    #             if p in sdist:
    #                 continue
    #             sdist[p] = d
    #             for n in neighs(p, nd4a):
    #                 c = mp.get(n, '.')
    #                 if c != '#':
    #                     nf.add((n, d+1))

    # for b in bs:
    #     f = set()
    #     seen = set()
    #     f.add((b, sdist[b]))
    #     while f:
    #         p, d = f.pop()
    #         sgold[p] = True
    #         for n in neighs(p, nd4a):
    #             nd = sdist.get(n, -1)
    #             if nd == d-1:
    #                 f.add((n, nd))

    #     print(sdist[g])
    #     for p in sgold:
    #         mp[p] = ':'

    # printmp(mp, rows, cols)


    nf = set()
    dist = {}

    ibs = tuple(sorted(bs))
    igs = tuple(sorted(gs))
    nf = list()
    nf.append((0, igs))
    while nf:
        f = list(sorted(nf))
        nf = list()
        while f:
            dis, bs = f.pop()
            print(dis, bs)
            # print(w, dis, bs)
            if bs in dist:
                continue
            if bs == ibs:
                return dis
            # print(dis, bs)
            dist[bs] = dis
            random.shuffle(nd4a)
            for d in nd4a:
                dnbs = []
                dy, dx = d
                for b in bs:
                    cand = [b] + list(neighs(b, nd4a))
                    bcs = []
                    for c in cand:
                        cy, cx = c
                        ny, nx = cy+dy, cx+dx
                        n = ny, nx
                        if mp.get(n, ' ') == '#':
                            n = c
                        if n == b:
                            bcs.append(c)
                    dnbs.append(bcs)
                # print(d, dnbs)
                for nbs in product(*dnbs):
                    cnbs = tuple(sorted(nbs))
                    if cnbs not in dist:
                        nf.append((dis+1, cnbs))

    return dist[ibs]

p = 1
for rn, _ in enumerate(regions):
    n = solr(rn)
    print(' ', n)
    print()
    p *= n



print("?")
print(p)
