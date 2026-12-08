from lib import *
# import networkx as nx
# sys.setrecursionlimit(2999)

lines = inputlines()
# rows, cols, mp, rmp = readmp(lines)
# rows, cols, mp, rmp = widemp(mp)
# printmp(mp, rows, cols)

s = 0
args = {}
for l in lines:
    k, _,  v = l.partition(': ')
    args[k] = v

seed = args['Seed']
pws = int(args['Password start'])
pwl = int(args['Password length'])


pw = seed
n = 0
while True:
    n += 1
    pw += pw[n-1:2*n-1][::-1]
    print(pw)
    if len(pw) > pws + pwl:
        break

print(pw[pws-1:pws+pwl-1])


print("?")
print(s)
