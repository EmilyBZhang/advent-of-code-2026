import sys
from collections import defaultdict

points_xy = defaultdict(set)
points = set()
for x, line in enumerate(sys.stdin.readlines()):
    for y, c in enumerate(line.strip()):
        if c == '#':
            points_xy[x].add(y)
            points.add((x, y))

p1 = 0
for x, Y in list(points_xy.items()):
    for y1 in Y:
        for y2 in Y:
            if y1 >= y2:
                continue
            d = y2 - y1
            p1 += {y1, y2} < points_xy[x + d]
print(p1)

quad_p2 = 0
for x1, y1 in points:
    for x2, y2 in points:
        if (x1, y1) == (x2, y2):
            continue
        dx = x2 - x1
        dy = y2 - y1
        quad_p2 += {(x2 + dy, y2 - dx), (x1 + dy, y1 - dx)} < points
p2 = quad_p2 // 4
print(p2)
