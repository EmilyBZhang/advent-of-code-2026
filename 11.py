import re
import sys

lines = sys.stdin.read().splitlines()
globals = {"acc": 2026}
line_pattern = re.compile(r"acc = (acc \+ \-?\d+|\-?\d+ \- acc)( if acc [<>] \-?\d+)?")
for line in lines:
    assert line_pattern.fullmatch(line), line
    if "if" in line:
        line += " else acc"
    exec(line, globals)  # noqa: S102
p1 = globals["acc"]
print(p1)

ranges = [(2026, 2026)]
for line in reversed(lines):
    exp, cond = line_pattern.fullmatch(line).groups()
    a, op, b = exp.split()[-3:]
    x = int(b) if op == "+" else int(a)

    def calc(lower: int, upper: int, op: str = op, x: int = x):
        return (lower - x, upper - x) if op == "+" else (x - upper, x - lower)

    next_ranges = []
    for lower, upper in ranges:
        if not cond:
            next_ranges.append(calc(lower, upper))
            continue

        ineq, _c = cond.split()[-2:]
        c = int(_c)

        def comp(x: int, ineq: str = ineq, c: int = c) -> bool:
            return x > c if ineq == ">" else x < c

        if not comp(lower):
            next_ranges.append((lower, min(upper, c)))
        if not comp(upper):
            next_ranges.append((max(lower, c), upper))

        l1, u1 = calc(lower, upper)
        if comp(l1):
            next_ranges.append((l1, min(u1, c - 1)))
        if comp(u1):
            next_ranges.append((max(l1, c + 1), u1))

    ranges.clear()
    next_ranges.sort()
    for l1, u1 in next_ranges:
        if l1 > u1:
            continue
        if not ranges:
            ranges.append((l1, u1))
            continue
        l0, u0 = ranges[-1]
        assert l0 <= l1
        if l1 > u0 + 1:
            ranges.append((l1, u1))
            continue
        if u1 <= u0:
            continue
        ranges[-1] = (l0, u1)

p2 = sum(upper - lower + 1 for lower, upper in ranges)
print(p2)
