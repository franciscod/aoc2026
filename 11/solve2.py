from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

def parse(s):
    a, op, b = s.split()
    if a == "acc":
        if op == "+":
            return ("affi", 1, int(b))
        if op in ("<", ">"):
            return ("cond", op, int(b))
    if b == "acc" and op == "-":
        return ("affi", -1, int(a))
    raise ValueError

def inv(a, b, lo, hi):
    if a == 1:
        return (lo - b, hi - b)
    return (b - hi, b - lo)

def intersect(iv, lo, hi):
    a, b = iv
    nl, nh = max(a, lo), min(b, hi)
    if nl > nh:
        return None
    return (nl, nh)

def capply(*args):
    return csplit(*args)[0]

BIG = 10**40
def csplit(op, k, lo, hi):
    if op == "<":
        return (
            intersect((lo, hi), -BIG, k - 1),
            intersect((lo, hi), k, BIG),
        )
    else:
        return (
            intersect((lo, hi), k + 1, BIG),
            intersect((lo, hi), -BIG, k),
        )

def merge(ivs):
    ivs = [iv for iv in ivs if iv is not None]
    if not ivs:
        return []
    ivs.sort()
    merged = [ivs[0]]
    for lo, hi in ivs[1:]:
        plo, phi = merged[-1]
        if lo <= phi + 1:
            merged[-1] = (plo, max(phi, hi))
        else:
            merged.append((lo, hi))
    return merged

steps = []
for l in lines:
    l = l.split("acc = ")[1]
    if " if " in l:
        ls, _, rs = l.partition(" if ")
        steps.append((parse(ls), parse(rs)))
    else:
        steps.append((parse(l), None))

ivs = [(2026, 2026)]

for op, cond in reversed(steps):
    _, a, b = op
    next_ivs = []
    for iv in ivs:
        if cond is None:
            next_ivs.append(inv(a, b, *iv))
            continue
        _, cop, ck = cond

        cand = inv(a, b, *iv)
        next_ivs.append(capply(cop, ck, *cand))

        _, f = csplit(cop, ck, *iv)
        next_ivs.append(f)

    ivs = merge(next_ivs)

s = sum(hi - lo + 1 for lo, hi in ivs)
print(s)
