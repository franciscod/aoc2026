from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

eqs = []
syms = set()
s = 0
for l in lines:
    what, _, rest = l.partition(' is ')
    # if what in coords:
        # print("!", what, rest, coords[what])
    if rest.startswith('at'):
        rest = rest.split(' ')[1]
        x, y = (int(n) for n in rest.split(','))
        sx = Symbol('X'+ what)
        sy = Symbol('Y'+ what)
        here = [
                sx-x,
                sy-y,
                ]
        eqs += here
        # print(what, here)
    elif rest.startswith('between'):
        rw = rest.split(' ')
        sxw = Symbol('X'+ what)
        syw = Symbol('Y'+ what)
        sxa = Symbol('X'+ rw[1])
        sya = Symbol('Y'+ rw[1])
        sxb = Symbol('X'+ rw[3])
        syb = Symbol('Y'+ rw[3])

        here = [
                (sxa+sxb)-sxw*2,
                (sya+syb)-syw*2,
            ]
        eqs += here
        # print(what, here)
    elif 'from' in rest:
        coordsp, point = rest.split(' from ')
        dx, dy = (int(n) for n in coordsp.split(','))
        sxw = Symbol('X'+ what)
        syw = Symbol('Y'+ what)
        sxo = Symbol('X'+ point)
        syo = Symbol('Y'+ point)
        here = [
                (sxo+dx)-sxw,
                (syo+dy)-syw,
            ]
        eqs += here
        # print(what, here)
    else:
        raise ValueError

    s += len(l)

# pprint(eqs)

print("...")
r = solve(eqs)
# print(r)
k="X"
sx = r[Symbol(f'X{k}')]
sy = r[Symbol(f'Y{k}')]
print(f'{sx},{sy}')

