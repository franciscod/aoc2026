from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
bs = []
for l in lines:
    buttons = l.split()
    for b in buttons:
        assert (b[0] + b[-1] == "[]")
        b = b[1:-1]

        try:
            print(b)
            if '->' in b:
                a, _, c = b.partition('->')
                bs.append(('repl', int(a), int(c)))
                continue
            if b == "oct":
                bs.append(('oct', None))
                continue
            if b == "bksp":
                bs.append(('bksp', None))
                continue
            if b[0] == "*":
                bs.append(('mul', int(b[1:])))
                continue
            if b[0] == "/":
                bs.append(('div', int(b[1:])))
                continue
            if str(int(b)) == b:
                bs.append(('app', int(b)))
                continue
        except Exception:
            continue
        raise ValueError
    print(bs)
    s += len(l)

iv = 0
def apply(v, act):
    k, *args = act
    if k == "app":
        return int(str(v) + str(args[0]))
    if k == "mul":
        return v * args[0]
    if k == "div":
        return v // args[0]
    if k == "oct":
        return int(oct(v)[2:])
    if k == "bksp":
        return int("0" + str(v)[:-1])
    if k == "repl":
        a, c = args
        return int("0" + str(v).replace(str(a), str(c)))


print("---")
seen = set([(0, 0)])
seenn = set([0])
f = set([(0, 0)])
more = True
while more:
    more = False
    nf = set()
    for (n, pk) in f:
        # if pk >= 3:
        #     continue
        for b in bs:
            # print(n, b)
            nv = apply(n, b)
            if nv not in seenn:
                if len(str(nv)) <= 4:
                    print(nv)
                    nf.add((nv, pk+1))
                    seen.add((nv, pk+1))
                    seenn.add(nv)
                    more = True
    f = nf


print("?")
uniq = set()
for n, pk in seen:
    uniq.add(n)
print(sum(uniq))
