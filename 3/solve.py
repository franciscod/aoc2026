from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

def issquare(ys, xs):
    for ys in (y, y2):
        for xs in (x, x2):
            c = mp.get((ys, xs))
            if c != "#":
                return False
    return True

s = 0
for y in range(rows):
    for y2 in range(rows):
        if y >= y2: continue
        for x in range(cols):
            x2 = y2 - y + x
            if x >= x2: continue
            if issquare((y, y2), (x, x2)):
                s += 1

print("?")
print(s)
