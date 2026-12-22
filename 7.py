import re
import sys
from abc import ABC
from collections import defaultdict, deque
from dataclasses import dataclass

import sympy as sp

text = sys.stdin.read()
nodes = {node: sp.symbols(f"{node}:2") for node in set(re.findall(r"[A-Z]+", text))}

known: dict[str, tuple[int, int]] = {}
eqs: list[sp.Eq] = []


class Dep(ABC):
    node: str

    def deps(self) -> list[str]:
        pass

    def resolve(self) -> tuple[int, int] | None:
        pass


dep_tree: defaultdict[str, list[Dep]] = defaultdict(list)


@dataclass
class FromDep(Dep):
    node: str
    dx: int
    dy: int
    from_: str

    def deps(self):
        return [self.from_]

    def resolve(self):
        if self.from_ in known:
            x0, y0 = known[self.from_]
            known[self.node] = (x0 + self.dx, y0 + self.dy)
            return known[self.node]
        return None


@dataclass
class BetweenDep(Dep):
    node: str
    a: str
    b: str

    def __eq__(self, other):
        return {self.a, self.b} == {other.a, other.b}

    def deps(self):
        return [self.a, self.b]

    def resolve(self):
        if self.a in known and self.b in known:
            x1, y1 = known[self.a]
            x2, y2 = known[self.b]
            known[self.node] = ((x1 + x2) // 2, (y1 + y2) // 2)
            return known[self.node]
        return None


deps_q: deque[Dep] = deque()
for line in text.splitlines():
    match line:
        case line if "is at" in line:
            node, *_, coords = line.split()
            x, y = map(int, coords.split(","))
            known[node] = (x, y)
            nx, ny = nodes[node]
            eqs.append(sp.Eq(nx, x))
            eqs.append(sp.Eq(ny, y))
        case line if "from" in line:
            node, _, coords, _, from_ = line.split()
            dx, dy = map(int, coords.split(","))
            dep = FromDep(node, dx, dy, from_)
            deps_q.append(dep)
            dep_tree[node].append(dep)
            nx, ny = nodes[node]
            fx, fy = nodes[from_]
            eqs.append(sp.Eq(fx + dx, nx))
            eqs.append(sp.Eq(fy + dy, ny))
        case line if "between" in line:
            node, *_, a, _, b = line.split()
            dep = BetweenDep(node, a, b)
            deps_q.append(dep)
            dep_tree[node].append(dep)
            nx, ny = nodes[node]
            ax, ay = nodes[a]
            bx, by = nodes[b]
            eqs.append(sp.Eq(ax / 2 + bx / 2, nx))
            eqs.append(sp.Eq(ay / 2 + by / 2, ny))
        case _:
            raise RuntimeError(line)

last_unresolved = dep
while "SHOVEL" not in known:
    dep = deps_q.popleft()
    if dep.resolve() is None:
        deps_q.append(dep)

x, y = known["SHOVEL"]
p1 = f"{x},{y}"
print(p1)


res = sp.solve(eqs, [node for nxy in nodes.values() for node in nxy])
nx, ny = nodes["X"]
p2 = f"{res[nx]},{res[ny]}"
print(p2)
