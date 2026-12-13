import re
import sys
from functools import cache

seed = sys.stdin.readline().split()[-1]
start, length = map(int, re.findall(r"\d+", sys.stdin.read()))

password = seed + seed[0]
n = 1
while len(password) < start + length:
    password += password[2 * n : n - 1 : -1]
    n += 1
p1 = password[start - 1 : start - 1 + length]
print(p1)


@cache
def deduce_letter(pos: int) -> str:
    if pos < len(seed):
        return seed[pos]
    y = pos - len(seed)
    n = int(-0.5 + (0.25 + 2 * y) ** 0.5)
    offset = pos - (len(seed) + n * (n + 1) // 2)
    return deduce_letter(2 * n - offset)


start += 100000000000000
p2 = ''.join(map(deduce_letter, range(start - 1, start + length - 1)))
print(p2)
