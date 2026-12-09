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

# printmp(mp, cols, rows)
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

s = 0
for y in range(rows):
    for x in range(cols):
        c = mp[y,x]
        pf = 1 + y + 1000*x
        s += cost.get(c, 0) * pf

am = {}
for y in range(rows):
    for x in range(cols):
        if mp.get((y,x)) == '#':
            am[y,x] = "#"
            for n in neighs((y,x), nd4ah):
                am[n] = "."
        else:
            am[y,x] = "@"
            if mp[y,x] in 'JL|':
                am[y-.5,x] = "|"
            if mp[y,x] in '7F|':
                am[y+.5,x] = "|"
            if mp[y,x] in '7J-':
                am[y,x-.5] = "-"
            if mp[y,x] in 'FL-':
                am[y,x+.5] = "-"

for y in range(-1, rows*2):
    am[y/2, -0.5] = "."
    am[y/2, cols-0.5] = "."

for x in range(-1, cols*2):
    am[-0.5, x/2] = "."
    am[rows-0.5, x/2] = "."

ccols = {}
colchain = {}
def getcol(p):
    c = ccols.get(p)
    while c in colchain:
        c = colchain[c]
    return c



PALETTE = [
    196, 202, 208, 214, 220, 190, 154, 46,
    48,  50,  51,  39,  33,  27,  21,  57,
    93,  129, 165, 201, 198, 161, 130, 172,
    106, 34,  30,  24,  61,  97,  133, 245,
]

def loose_end(p):
    if mp.get(p) == None:
        return False
    if mp.get(p) == "#":
        return False

    c = 0
    for n in neighs(p, nd4ah):
        if am.get(n, ' ') in '-|+':
            c += 1
    if c <= 1:
        return True
    return False


colremap = {}
def printam(s=False):
    print()
    for y in range(-1, rows*2):
        for x in range(-1, cols*2+1):
            c = am.get((y/2,x/2), ' ')
            if c == '@':
                col = getcol((y/2, x/2))
                if col:
                    col = colremap.get(col, col)
                    color_id = PALETTE[col%len(PALETTE)]
                    ansi_fg = f"\033[38;5;{color_id}m"
                    ansi_bg = f"\033[48;5;{color_id}m"
                    black_fg = f"\033[30m"
                    reset = "\033[0m"
                    c = str(col).zfill(3)
                    p = (y/2, x/2)
                    if loose_end(p):
                        print(f"{ansi_bg}{black_fg}{c}{reset}", end='')
                    else:
                        print(f"{ansi_fg}{c}{reset}", end='')
                    continue
            if s:
                if c in '.0':
                    c = ' '
            print(c, end='')
            print(c, end='')
            print(c, end='')
        print()

# printam()

def block():
    for y in range(rows):
        for x in range(cols):
            p = y, x
            c = 0
            for n in neighs(p, nd4ah):
                if am.get(n, ' ') in '-|+':
                    c += 1
            if c == 2:
                for n in neighs(p, nd4ah):
                    if not (am.get(n, ' ') in '-|+'):
                        am[n] = '.'

block()


def paint(p, c):
    if getcol(p) == c:
        return

    assert getcol(p) == None

    ccols[p] = c
    edges = set()
    for e in neighs(p, nd4ah):
        if am.get(e, ' ') in '-|+':
            edges.add(e)

    mores = set()
    for e in edges:
        for n in neighs(e, nd4ah):
            if am.get(n) == "@":
                y, x = n
                y, x = int(y), int(x)
                mores.add((y, x))

    for m in mores:
        paint(m, c)


def col():
    ncol = 0
    for y in range(rows):
        for x in range(cols):
            p = y, x
            if not getcol(p):
                ncol += 1
                paint(p, ncol)


def paintblock(p):
    c = getcol(p)
    py, px = p
    for n in neighs(p, nd4a):
        if getcol(n) == c:
            ny, nx = n
            ey, ex = (ny+py)/2, (nx+px)/2
            e = ey, ex
            ec = am.get(e, ' ')
            if ec == ' ':
                am[ey,ex] = '.'

def fullblock(p):
    py, px = p
    p = y, x
    conns = []
    for e in neighs(p, nd4ah):
        if am.get(e, ' ') in '-|+':
            conns.append(e)
    if len(conns) == 2:
        for e in neighs(p, nd4ah):
            if am.get(e, ' ') == ' ':
                am[e] = "!"

col()

def conn1():
    prog = False
    ofs = set()
    for y in range(rows):
        for x in range(cols):
            p = y, x
            frees = []
            for e in neighs(p, nd4ah):
                if am.get(e, ' ') == ' ':
                    frees.append(e)
            if len(frees) == 1:
                ofs.add((p, frees[0]))

    for p, e in ofs:
        for n in neighs(e, nd4ah):
            amn = am.get(n)
            if amn == "@":
                cn = getcol(n)
                cp = getcol(p)
                if cn == cp:
                    continue
                prog = True
                am[e] = '+'
                colchain[cn] = cp
    return prog

while True:
    # printam()
    # print("paintblock..")
    for y in range(rows):
        for x in range(cols):
            p = y, x
            paintblock(p)

    # printam()
    # print("fullblock..")
    for y in range(rows):
        for x in range(cols):
            p = y, x
            fullblock(p)

    # printam()
    # print("conn1..")
    prog = False
    prog = conn1()

    if not prog:
        break


curcols = set()
rc = 0
for y in range(rows):
    for x in range(cols):
        p = y, x
        if mp.get(p) != "#":
            c = getcol(p)
            curcols.add(c)
            if c not in colremap:
                colremap[c] = rc
                rc += 1

# printam()
# print(curcols)

# assert(len(curcols) == 1)
# printam()

def connect_loose():
    all_loose = set()
    for y in range(rows):
        for x in range(cols):
            p = y, x
            if loose_end(p):
                c = getcol(p)
                all_loose.add((p, c))

    edges = set()
    edgesof = defaultdict(set)
    verts = []
    loosesofc = defaultdict(set)
    for p, pc in all_loose:
        loosesofc[pc].add(p)
        verts.append((pc, p))
        for n in neighs(p, nd4a):
            nc = getcol(n)
            if loose_end(n) and nc != pc:
                e = ('?', tuple(sorted((n, p))))
                edges.add(e)
                edgesof[n].add(e)
                edgesof[p].add(e)

    for pc, ns in loosesofc.items():
        e = ('c', tuple(sorted(ns)))
        edges.add(e)
        for n in ns:
            edgesof[n].add(e)

    def walk(cuts):
        seen = set()
        more = set()
        has_nom1 = False
        for c, v in verts:
            more.add(v)
        while more:
            m = more.pop()
            if m in seen:
                continue
            seen.add(m)
            #print(m)
            #print("nomclear")
            nom = set()
            es = edgesof[m]
            for e in es:
                if e in cuts:
                    continue
                k, ns = e
                for n in ns:
                    more.add(n)
                    if m != n:
                        nom.add(n)
            if len(nom) == 1:
                has_nom1 = True
                # print("HAS NOM1", m, e, nom)
                # print(getcol(m))
                # print(colremap[getcol(m)])
                # print(edgesof[m])

        return len(seen), has_nom1

    def removing(e):
        return set([e])

    omgs = set()
    t = len(verts)
    for e in edges:
        k, ns = e
        if k == '?':
            cuts = removing(e)
            # print("trying with cuts:", cuts)
            r, omg = walk(cuts)
            if omg:
                omgs.add(e)
                # print("OMG!", e)
                # break

    with open("graph.dot", 'w') as f:
        f.write("graph {\n")
        for e in edges:
            l, ns = e
            if len(ns) > 1:
                (s, t) = ns
                if l == "c":
                    ex = "penwidth=3"
                else:
                    ex = "penwidth=1"
                if e in omgs:
                    ex = "color=red, penwidth=5"

                sc = colremap[getcol(s)]
                tc = colremap[getcol(t)]
                f.write(f'  "{s}\\n{sc}" -- "{t}\\n{tc}" [label="{l}" {ex}]\n')
        f.write("}\n")


    return omgs



    # clus = []
    # clusp = {}
    # for p, pc in all_loose:
    #     if p in clusp:
    #         continue

    #     more = set()
    #     more.add(p)
    #     cl = set()
    #     clus.append(cl)
    #     while more:
    #         m = more.pop()
    #         clusp[m] = cl
    #         cl.add(m)
    #         for n in neighs(m, nd4a):
    #             if not loose_end(n):
    #                 continue
    #             if n in clusp:
    #                 continue
    #             more.add(n)

    # for cl in clus:
    #     l = len(cl)
    #     if l <= 4:
    #         print(len(cl), cl)




def crits():
    for e in connect_loose():
        k, (a, b) = e
        ay, ax = a
        by, bx = b
        ey, ex = (ay+by)/2, (ax+bx)/2
        e = ey, ex
        ec = am.get(e, ' ')
        assert ec == ' '
        am[e] = '+'
        ca = getcol(a)
        cb = getcol(b)
        if ca == cb:
            continue
        colchain[ca] = cb
    else:
        return False
    return True

while True:
    prog = crits()
    # printam()
    # print("paintblock..")
    for y in range(rows):
        for x in range(cols):
            p = y, x
            paintblock(p)

    # printam()
    # print("fullblock..")
    for y in range(rows):
        for x in range(cols):
            p = y, x
            fullblock(p)

    # printam()
    # print("conn1..")
    prog = prog or conn1()

    if not prog:
        break

print(len(curcols))
curcols = set()
for y in range(rows):
    for x in range(cols):
        p = y, x
        if mp.get(p) != "#":
            c = getcol(p)
            curcols.add(c)

def connect_loose_last():
    all_loose = set()
    for y in range(rows):
        for x in range(cols):
            p = y, x
            if loose_end(p):
                all_loose.add(p)

    if len(all_loose) == 2 and len(curcols) == 1:
        a, b = all_loose
        ay, ax = a
        by, bx = b
        ey, ex = (ay+by)/2, (ax+bx)/2
        e = ey, ex
        ec = am.get(e, ' ')
        am[e] = '+'

connect_loose_last()
# printam()
# print(len(curcols))



CHARS = {
    # ^v<>
    0b0101: "F",
    0b0011: "-",
    0b0110: "7",
    0b1001: "L",
    # 0b0010: "?",
    # 0b1000: "?",
    # 0b0100: "?",
    # 0b0001: "?",
    # 0b0000: "?",
    0b1010: "J",
    0b1100: "|",
    # 0b1011: "?",
    # 0b1110: "?",
    # 0b0111: "?",
}

def printamo():
    s = 0
    for y in range(rows):
        for x in range(cols):
            p = y, x
            pf = ""
            if mp.get(p, ' ') == "#":
                print("#", end='')
                continue

            for n in neighs(p, nd4ah):
                pf += ("1" if am.get(n, ' ') in "|-+" else "0")
            b = int(pf, 2)
            c = CHARS.get(b, '?')
            pf = 1 + y + 1000*x
            s += cost.get(c, 0) * pf
            print(c, end='')

        print()
    print(s)

# printam()
printamo()
