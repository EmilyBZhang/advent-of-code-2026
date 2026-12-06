import sys
from collections import defaultdict, deque
from dataclasses import dataclass

neighbors = defaultdict(set)
for line in sys.stdin.readlines():
    first, rest = line.strip().split("-")
    first_num = int(first)
    rest_nums = {int(x) for x in rest.split(",")}
    neighbors[first_num] |= rest_nums
    for num in rest_nums:
        neighbors[num].add(first_num)

corners = sorted(node for node, edges in neighbors.items() if len(edges) == 2)

q = deque(corners)
seen = set(q)
while len(seen) < len(neighbors) - 1:
    curr = q.popleft()
    for neighbor in neighbors[curr]:
        if neighbor not in seen:
            seen.add(neighbor)
            q.append(neighbor)
p1 = max(set(neighbors) - seen)
print(p1)


@dataclass
class Vec2:
    x: int
    y: int

    def __add__(self, other):
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Vec2(self.x * other.x, self.y * other.y)

    def __str__(self):
        return f"{self.x},{self.y}"


DISTANCES = {corner: {corner: 0} for corner in corners}
for corner in corners:
    D = DISTANCES[corner]
    q = deque(D)
    while q:
        curr = q.popleft()
        dist = D[curr]
        for neighbor in neighbors[curr]:
            if neighbor not in D:
                D[neighbor] = dist + 1
                q.append(neighbor)


MAX_DIST = max(DISTANCES[corners[0]].values())
C0, CX, CY = [corner for corner in corners if DISTANCES[corners[0]][corner] != MAX_DIST]
SIDE = MAX_DIST // 2
OFFSET = Vec2(0, 0)
MUL = Vec2(1, 1)


def get_coords(index: int) -> Vec2:
    return OFFSET + MUL * Vec2(
        (SIDE + DISTANCES[C0][index] - DISTANCES[CX][index]) // 2,
        (SIDE + DISTANCES[C0][index] - DISTANCES[CY][index]) // 2,
    )


p1 = Vec2(47, 30)
p2 = Vec2(29, 59)
p3 = Vec2(56, 35)

p21 = p2 - p1
v21 = get_coords(2) - get_coords(1)
if (abs(v21.x), abs(v21.y)) == (abs(p21.y), abs(p21.x)):
    CX, CY = CY, CX
v21 = get_coords(2) - get_coords(1)
if v21.x == -p21.x:
    MUL.x = -1
if v21.y == -p21.y:
    MUL.y = -1
OFFSET = p1 - get_coords(1)

assert get_coords(1) == p1
assert get_coords(2) == p2
assert get_coords(3) == p3

p2 = get_coords(2026)
print(p2)
