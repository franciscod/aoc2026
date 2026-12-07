from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

coords = {}
s = 0
for l in lines:
    what, _, rest = l.partition(' is ')
    if rest.startswith('at'):
        rest = rest.split(' ')[1]
        coords[what] = ('pos', *(int(n) for n in rest.split(',')))
        print(what, coords[what])
    elif rest.startswith('between'):
        rw = rest.split(' ')
        coords[what] = ('bet', rw[1], rw[3])
        print(what, coords[what])
    elif 'from' in rest:
        coordsp, point = rest.split(' from ')
        coords[what] = ('from', point, *(int(n) for n in coordsp.split(',')))
        print(what, coords[what])
    else:
        print (what, rest)

    s += len(l)

def eval(what):
    print(what)
    c, *rest = coords[what]

    if c == "bet":
        a, b = rest
        ax, ay = eval(a)
        bx, by = eval(b)
        return (ax+bx)//2,(ay+by)//2

    if c == "pos":
        return rest

    if c == "from":
        a, dx, dy = rest
        ax, ay = eval(a)
        return (ax+dx, ay+dy)

    print(what, c)
    raise ValueError

print(','.join(str(c) for c in eval("SHOVEL")))
