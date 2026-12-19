import heapq
import sys
from collections import deque

regions = sys.stdin.read().split("\n\n")
DY = [0, 1, 0, -1]
DX = [1, 0, -1, 0]

p1 = 1
p2 = 1
for region in regions:
    grid = region.splitlines()
    H, W = len(grid), len(grid[0])
    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []
    for y in range(H):
        for x in range(W):
            if grid[y][x] == "@":
                robots.append((y, x))
            elif grid[y][x] == "S":
                shelters.append((y, x))

    shelter_dists = {shelter: 0 for shelter in shelters}
    q = deque(shelter_dists)
    dist = 0
    rem = len(q)
    while q:
        y, x = q.popleft()
        for dy, dx in zip(DY, DX):
            y1 = y + dy
            x1 = x + dx
            if (y1, x1) not in shelter_dists and grid[y1][x1] != "#":
                shelter_dists[y1, x1] = dist + 1
                q.append((y1, x1))
        rem -= 1
        if rem == 0:
            dist += 1
            rem = len(q)
    p1 *= sum(shelter_dists[robot] for robot in robots)

    start = tuple(robots)
    end = tuple(shelters)
    dists = {start: 0}
    priority = {start: max(shelter_dists[robot] for robot in start)}
    pq = [(priority[start], start)]
    while pq:
        f, curr = heapq.heappop(pq)
        if f > priority.get(curr, float('inf')):
            continue
        if curr == end:
            break
        for dy, dx in zip(DY, DX):
            neighbor = tuple(
                (y1, x1) if grid[y1 := y + dy][x1 := x + dx] != "#" else (y, x)
                for y, x in curr
            )
            if (d := 1 + dists[curr]) < dists.get(neighbor, float('inf')):
                dists[neighbor] = d
                priority[neighbor] = d + max(shelter_dists[robot] for robot in neighbor)
                heapq.heappush(pq, (priority[neighbor], neighbor))
    p2 *= dists[end]

print(p1)
print(p2)
