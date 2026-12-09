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

nexts = set()
nexts.add((0,0))
nexts.add((rows-1,0))
nexts.add((rows-1, cols-1))
nexts.add((0, cols-1))

def mpass(nexts=None):
    if nexts is None:
        nexts = set()
    for p in mp:
        for n in neighs(p,nd4a):
            nexts.add(n)
    while nexts:
        p = nexts.pop()
        more = deduce(p)
        if more:
            for n in neighs(p,nd4a):
                nexts.add(n)

mpass(nexts)

cost = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
}

poss = {}
def deduce2(p):
    ns = list(neighs(p,nd8))
    # print(y, x, ns)
    cs = [mp.get(n, '#') for n in ns]
    # print("".join(mp.get(n, '#') for n in ns[0:3]))
    # print("".join(mp.get(n, '#') for n in (ns[3], p, ns[4])))
    # print("".join(mp.get(n, '#') for n in ns[5:8]))

    cands = set(('-', '|', 'F', '7', 'L', 'J'))

    def rem(c):
        if c in cands:
            cands.remove(c)

    if cs[1] in '-LJ#':
        rem('|')
        rem('J')
        rem('L')
    if cs[3] in '|J7#':
        rem('-')
        rem('J')
        rem('7')
    if cs[4] in '|LF#':
        rem('-')
        rem('L')
        rem('F')
    if cs[6] in '-F7#':
        rem('|')
        rem('7')
        rem('F')

    if cs[1] in '|7F':
        rem('-')
        rem('7')
        rem('F')
    if cs[3] in '-LF':
        rem('|')
        rem('L')
        rem('F')
    if cs[4] in '-J7':
        rem('|')
        rem('J')
        rem('7')
    if cs[6] in '|LJ':
        rem('-')
        rem('J')
        rem('L')

    poss[p] = cands

def sps(p):
    c = mp.get(p, '#')
    if c != '.':
        return '///'

    s = ''.join(poss[p])
    return f'{s:3}'


def supp(p, c, over=None):
    if over is None:
        over = {}

    over[p] = c

    def omp(p):
        c = over.get(p)
        if c:
            return c
        return mp.get(p, '#')

    ns = list(neighs(p,nd8))
    print("".join(omp(n) for n in ns[0:3]))
    print("".join(omp(n) for n in (ns[3], p, ns[4])))
    print("".join(omp(n) for n in ns[5:8]))



    del over[p]



def deduce3(p):
    y, x = p
    ns = list(neighs(p,nd4a))
    # print(y, x, ns)
    cs = [mp.get(n, '#') for n in ns]
    print()
    print("    " + " ".join(sps(n) for n in ns[0:1]))
    print(" ".join(sps(n) for n in (ns[2], p, ns[3])))
    print("    " + " ".join(sps(n) for n in ns[1:2]))
    print()

    for c in poss[p]:
        print(supp(p, c))

    exit(0)

s = 0
for y in range(rows):
    for x in range(cols):
        c = mp[y,x]
        pf = 1 + y + 1000*x
        s += cost.get(c, 0) * pf

am = {}
for y in range(rows):
    for x in range(cols):
        am[y,x] = "@"
        if mp[y,x] in 'JL|':
            am[y-.5,x] = "|"
        if mp[y,x] in '7F|':
            am[y+.5,x] = "|"
        if mp[y,x] in '7J-':
            am[y,x-.5] = "-"
        if mp[y,x] in 'FL-':
            am[y,x+.5] = "-"

printmp(mp, rows, cols)
for y in range(rows*2):
    for x in range(rows*2):
        print(am.get((y/2,x/2), ' '), end='')
    print()


# printmp(mp, rows, cols)
print("?")
print(s)
