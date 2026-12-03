from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)
print(mp)

def psquare(y0, x0, dy, dx):
    y1, x1 = (y0+dy, x0+dx)
    y2, x2 = (y1+dx, x1-dy)
    y3, x3 = (y2-dy, x2-dx)

    ps = (
            (y0, x0),
            (y1, x1),
            (y2, x2),
            (y3, x3),
        )
    for p in ps:
        c = mp.get(p)
        if c != "#":
            return set()
    return ps

squares = set()
s = 0
for y in range(rows):
    for x in range(cols):
        if mp.get((y, x)) != "#":
            continue
        for dy in range(-rows, rows):
            for dx in range(-cols, cols):
                if (dy, dx) == (0, 0): continue
                ps = psquare(y, x, dy, dx)
                if ps:
                    sq = tuple(sorted(ps))
                    print(sq)
                    squares.add(sq)

print("?")
print(len(squares))
