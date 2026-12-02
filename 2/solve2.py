from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
patt = "roygbv"
line  = lines[0]

def dist(pos, c):
    i = patt.find(c)
    n = i
    while n <= pos:
        n += len(patt)
    d = n - pos
    return d

rem = Counter(line)

pos = 0
while rem:
    fc = None
    fd = 0
    for c in rem.keys():
        if rem[c] == 0:
            continue
        cd = dist(pos, c)
        if cd > fd:
            fd = cd
            fc = c
    if not fc:
        break
    rem[fc] -= 1
    print(fc)
    s += fd
    pos += fd

print(s)
