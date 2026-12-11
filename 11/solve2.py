from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

acc = 2026
s = 0
for l in lines:
    if "if" in l:
        l += "else acc"
    acc = eval(l[5:])

print(acc)
