from lib import *
import operator as op
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
c = Counter()
for l in lines:
    c[int(l)] += 1

print("?")
mc = c.most_common()[-3:]
print(mc)
p = 1
for x, c in mc:
    p *= x
print(p)

