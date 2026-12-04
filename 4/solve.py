from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

def loop(rs, d):
    dd = defaultdict(set)
    for i, c in rs:
        dd[i%d].add(c)
        if len(dd[i%d]) > 1:
            return False
    return True

def fit(l):
    rs = []
    for i, c in enumerate(l):
        if c == '?':
            continue
        rs.append((i, c))

    for d in range(1, len(l)+1):
        if loop(rs, d):
            return d

s = 0
for l in lines:
    k = fit(l)
    print(l, k)
    s += k


print("?")
print(s)
