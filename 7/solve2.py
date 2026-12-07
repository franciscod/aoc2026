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
        # print(what, coords[what])
    elif rest.startswith('between'):
        rw = rest.split(' ')
        coords[what] = ('bet', rw[1], rw[3])
        # print(what, coords[what])
    elif 'from' in rest:
        coordsp, point = rest.split(' from ')
        coords[what] = ('from', point, *(int(n) for n in coordsp.split(',')))
        # print(what, coords[what])
    else:
        raise ValueError
        # print (what, rest)

    s += len(l)

@lru_cache
def eval(what):
    # print(what)
    cw = coords.get(what)
    if not cw:
        return None, None

    c, *rest = cw

    if c == "bet":
        a, b = rest
        ax, ay = eval(a)
        bx, by = eval(b)
        if not ax or not bx:
            return None, None
        return (ax+bx)//2,(ay+by)//2

    if c == "pos":
        return rest

    if c == "from":
        a, dx, dy = rest
        ax, ay = eval(a)
        if not ax:
            return None, None
        return (ax+dx, ay+dy)

    # print(what, c)
    raise ValueError

alys = Counter()
alxs = Counter()
mp = {}
for w in coords:
    x, y = eval(w)
    if not x:
        continue
    div = 1
    dy, dx = y//div, x//div
    alys[dy] +=1
    alxs[dx] +=1
    # print(dy, dx)
    mp[dy,dx] = '#'

# for y, x in mp:
#     show = False
#     if y == min(alys):
#         top = x, y
#     if y == max(alys):
#         bot = x, y
# 
#     if x == min(alxs):
#         lef = x, y
#     if x == max(alxs):
#         rig = x, y
# 
# 
# tx, ty = top
# bx, by = bot
# lx, ly = lef
# rx, ry = rig
# 
# print(bx-tx, by-ty)
# print(rx-lx, ry-ly)

from math import gcd

sps = defaultdict(set)
for y1,x1 in mp:
    for y2,x2 in mp:
        if y2 < y1:
            continue
        g = gcd(abs(y2-y1), abs(x2-x1))
        if g <= 2:
            continue
        print(f"{g:3}: {y1},{x1} -> {y2},{x2}")
        dy = (y2-y1)//g
        dx = (x2-x1)//g
        print(f"   {dy},{dx}")
        ym, xm = y1, x1
        while ym != y2 and xm != y2:
            sps[ym, xm].add((y1,x1,y2,x2))
            ym += dy
            xm += dx

for p, segs in sps.items():
    if len(segs) == 1:
        continue
    # for y1, x1, y2, x2 in segs:

    #print(p, len(segs), segs)



print("done")

# sy = max(alys) - min(alys)
# sx = max(alxs) - min(alxs)
# by = min(alys)
# bx = min(alxs)

# from PIL import Image, ImageDraw
# img = Image.new("RGB", (max(alxs)+1, max(alys)+1), color=(0, 0, 0))
# draw = ImageDraw.Draw(img)
# draw.line((*top, *bot), fill=(255, 255, 255, 40))
# draw.line((*lef, *rig), fill=(255, 255, 255, 40))

# for y,x in mp:
#     if x == max(alxs):
#         print(f"{x},{y}")
#     px, py = x-bx, y-by
#     draw.line((px-4, py-4, px+4, py+4), fill=(255, 255, 255, 40))
#     draw.line((px-4, py+4, px+4, py-4), fill=(255, 255, 255, 40))
# img.save("pixel.png")

# 
# # for y in range(min(alys), max(alys)+1):
# #     for x in range(min(alxs), max(alxs)+1):
# #         print(1*mp.get((y,x), ' '), end='')
# #     print('|')
# # exit(0)
# 
# 
# # for y in alys:
# #     for y2 in alys:
# #         if y2 == y:
# #             continue
# #         for x in alxs:
# #             for x2 in alxs:
# #                 if x2 == x:
# #                     continue
# # 
# #                 if all(mp.get((yy, xx)) for yy in (y, y2) for xx in (x, x2)):
# #                     print("WTF") 
# 
# # for w in coords:
# #     x, y = eval(w)
# #     if x == max(alxs.keys()):
# #         print(w, x, y)
# 
# # print(alys.most_common())
# # print(alxs.most_common())
# # 
# # cy = alys.most_common()[0][0]
# # cx = alxs.most_common()[0][0]
# 
# def psquare(y0, x0, dy, dx):
#     y1, x1 = (y0+dy, x0+dx)
#     y2, x2 = (y1+dx, x1-dy)
#     y3, x3 = (y2-dy, x2-dx)
# 
#     ps = (
#             (y0, x0),
#             (y1, x1),
#             (y2, x2),
#             (y3, x3),
#         )
#     for p in ps:
#         c = mp.get(p)
#         if c != "#":
#             return set()
#     return ps
# 
# hits = Counter()
# midof = defaultdict(set)
# for y1,x1 in mp:
#     for y2,x2 in mp:
#         if (y1,x1) != (y2,x2):
#             if mp.get((y2+(y2-y1),x2+(x2-x1))):
#                 hits[y1, x1] += 1
#                 hits[y2, x2] += 1
#                 print("OPA")
# 
# print(hits.most_common())
# dirs = Counter()
# for y1,x1 in mp:
#     for y2,x2 in mp:
#         if (y1, x1) == (y2, x2):
#             continue
#         d = (y2-y1) / (x2-x1+0.00001)
#         d = int(d*1000)
#         dirs[y1,x1,d] += 1
# 
# dmc2 = dirs.most_common()[:10]
# print(dmc2)
# for (y1, x1, d1), k1 in dmc2:
#     print(y1, x1)
#     for y2,x2 in mp:
#         if (y1, x1) == (y2, x2):
#             continue
#         d = (y2-y1) / (x2-x1+0.00001)
#         d = int(d*1000)
#         if d == d1:
#             print(' ',y2, x2, y2-y1, x2-x1)
# 
# 
# for (cy, cx), k in hits.most_common()[:2]:
#     print(cy, cx)
#     for y in range(cy - 80, cy + 80):
#         for x in range(cx - 80, cx + 80):
#             print(mp.get((y,x), ' '), end='')
#         print(']')
