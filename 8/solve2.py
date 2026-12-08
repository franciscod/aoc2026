from lib import *
# import networkx as nx
sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
args = {}
for l in lines:
    k, _,  v = l.partition(': ')
    args[k] = v

BIG = 100000000000000
seed = args['Seed']
pws = int(args['Password start']) + BIG
pwl = int(args['Password length'])

def slf(n):
    return len(seed) + (n*(n+1))//2

# for n in range(12):
#     print(n, slf(n), n)

def stepof(n):
    if n <= len(seed):
        return 0, n
    s = 0
    while True:
        s += 1
        if n <= slf(s):
            return (s, n-slf(s-1))

# for n in range(1, 20):
#     print(n, stepof(n))

@lru_cache
def stepout(s, d = 0):
    # print(d * "  " + f"so {s}...")
    if s == 0:
        return seed

    # print("---")
    # print(d * "  ", f"step {s} returns {s} chars")
    # print(f"starts reading at string index {s}")
    # print(f"covered by previous step")
    # print(stepof(s))

    fs = stepof(s)
    ls = stepof(s*2)
    es = ls[0]+1
    # print(fs)
    # print(ls)

    ret = ""
    ss, si = fs
    while True:
        # print(d * "  ", "getting step+index", ss, si)
        so = stepout(ss, d+1)
        # print(d * "  ", f"so {ss} {so}")
        pc = so[si-1:]
        # print(d * "  ", "piece", pc)
        ret += pc
        ss += 1
        si = 1
        if ss == es:
            break

    ret = ret[:s]

    # print(fs, ls)
    # for n in range(s,2*s):
    #     ss, si = stepof(n)
    #     so = stepout(ss)
    #     print("piece", n,ss,si)
    #     ret += so[si-1]

    # print(f"so {s}!")
    return ret[::-1]

# for n in range(11):
#     print(n, "step rets", stepout(n))

def readat(n):
    ss, si = stepof(n)
    so = stepout(ss)
    # print(ss, si, so)
    return so[si-1]

ret = ""
for n in range(pws, pws+pwl):
    ret += readat(n)
print(ret)
