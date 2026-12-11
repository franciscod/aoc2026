from lib import *
import heapq

BIG = 10**40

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


    sdist = {}
    nf = set()
    for g in gs:
        nf.add((g, 0))
    while nf:
        f = nf
        nf = set()
        while f:
            p, d = f.pop()
            if p in sdist:
                continue
            sdist[p] = d
            for n in neighs(p, nd4a):
                c = mp.get(n, '.')
                if c != '#':
                    nf.add((n, d+1))


    ibs = tuple(sorted(bs))
    igs = tuple(sorted(gs))

    def score(state):
        return max((sdist[p] for p in state), default=0)

    pq = [(score(ibs), 0, ibs)]
    dist = {ibs: 0}
    while pq:
        _, dis, cur = heapq.heappop(pq)
        if dis > dist.get(cur, BIG):
            continue

        if cur == igs:
            return dis

        for dy, dx in nd4a:
            nxt = []
            possible = True
            for cy, cx in cur:
                ny, nx = cy + dy, cx + dx
                n = ny, nx
                if mp.get(n, ' ') == '#':
                    n = cy, cx
                if n not in sdist:
                    possible = False
                    break
                nxt.append(n)
            if not possible:
                continue

            cnbs = tuple(sorted(nxt))
            ndis = dis + 1
            if ndis < dist.get(cnbs, BIG):
                dist[cnbs] = ndis
                heapq.heappush(pq, (ndis + score(cnbs), ndis, cnbs))

    return -1

p = 1
for rn, _ in enumerate(regions):
    n = solr(rn)
    print(' ', n)
    print()
    p *= n



print("?")
print(p)
