import sys

program = sys.stdin.read().strip()
key = "roygbv"
m = len(key)


def walk(program):
    ans = 0
    i = 0
    for c in program:
        j = key.index(c)
        ans += ((j - i) % m) or m
        i = j
    return ans


p1 = walk(program)
print(p1)

if set(key).issubset(program):
    p2 = len(program) * (m - 1) + 1
else:
    p2 = walk(sorted(program, key=lambda c: key.index(c) or m, reverse=True))
print(p2)
