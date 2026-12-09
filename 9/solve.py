from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
rows, cols, mp, rmp = readmp(lines, keepdot=True)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
# for l in lines:
#     print(mp)

def decide(bd, cd):
    ub, db, lb, rb = bd
    uc, dc, lc, rc = cd
    bk = sum(1 if d else 0 for d in bd)
    ck = sum(1 if d else 0 for d in cd)
    if bk == 2:
        if ub and lb:
            return "F"
        if ub and rb:
            return "7"
        if ub and db:
            return "-"
        if db and lb:
            return "L"
        if db and rb:
            return "J"
        if lb and rb:
            return "|"
    if ck == 2:
        if dc and lc:
            return "7"
        if dc and rc:
            return "F"
        if uc and dc:
            return "|"
        if lc and rc:
            return "-"
        if uc and rc:
            return "L"
        if uc and lc:
            return "J"
    if bk <= 1 and ck <= 1:
        return None

    print(bd)
    print(cd)

    raise ValueError

def deduce(p):
    if mp.get(p) != '.':
        return
    cs = ''.join((mp.get(n, '#')) for n in neighs(p, nd4a))
    ub = cs[0] in "#-LJ"
    uc = cs[0] in "|F7"
    db = cs[1] in "#-F7"
    dc = cs[1] in "|LJ"
    lb = cs[2] in "#|J7"
    lc = cs[2] in "-LF"
    rb = cs[3] in "#|LF"
    rc = cs[3] in "-J7"

    bd = ub, db, lb, rb
    cd = uc, dc, lc, rc

    nc = decide(bd, cd)
    if nc:
        mp[p] = nc
        return True

more = True
while more:
    more = False
    for y in range(rows):
        for x in range(cols):
            more = more or deduce((y, x))

cost = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
}

s = 0
for y in range(rows):
    for x in range(cols):
        c = mp[y,x]
        pf = 1 + y + 1000*x
        s += cost.get(c, 0) * pf


printmp(mp, rows, cols)

print("?")
print(s)
