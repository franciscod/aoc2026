from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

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

def solrb(r, b):
    rows, cols, mp, rmp = readmp(r)
    mp[b] = '.'

    dist = {}
    nf = set()
    nf.add((b, 0))
    while nf:
        f = nf
        nf = set()
        while f:
            p, d = f.pop()
            if p in dist:
                continue
            dist[p] = d
            for n in neighs(p, nd4a):
                c = mp.get(n, '.') 
                if c == 'S':
                    return d+1
                if c != '#':
                    nf.add((n, d+1))

def solr(r):
    rows, cols, mp, rmp = readmp(r)
    rob = rmp['@']
    n = 0
    for b in rob:
        bn = solrb(r, b)
        print(bn)
        n += bn
    return n

p = 1
for r in regions:
    n = solr(r)
    print(' ', n)
    print()
    p *= n



print("?")
print(p)
