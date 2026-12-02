from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
pos = 0
patt = "roygbv"
for line in lines:
    for c in line:
        i = patt.find(c)
        n = i
        while n <= pos:
            n += len(patt)
        d = n - pos
        print(d, c)
        s += d
        pos = n

print(s)
