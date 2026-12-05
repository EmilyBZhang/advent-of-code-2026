import re
import sys
from collections import deque
from collections.abc import Callable


def make_action(button: str) -> Callable[[int], int]:
    match button.strip("[]"):
        case "bksp":
            return lambda x: x // 10
        case "oct":
            return lambda x: int(oct(x)[2:])
        case s if s.isdigit():
            return lambda x: x * 10 + int(s)
        case s if re.fullmatch(r"\*\d", s):
            return lambda x: x * int(s[1:])
        case s if re.fullmatch(r"/\d", s):
            return lambda x: x // int(s[1:])
        case s if re.fullmatch(r"\d\->\d", s):
            a, _, _, b = s
            return lambda x: int(str(x).replace(a, b))
    raise RuntimeError(button)


labels = sys.stdin.read().split()
actions = {label: make_action(label) for label in labels}

seen = {0}
q = deque(seen)
rem = len(q)
level = 0
while q:
    curr = q.popleft()
    seen.add(curr)
    for action in actions.values():
        neighbor = action(curr)
        if neighbor not in seen and neighbor < 10000:
            q.append(neighbor)
            seen.add(neighbor)
    rem -= 1
    if rem == 0:
        level += 1
        rem = len(q)
        if level == 3:
            p1 = sum(seen)
            print(p1)

p2 = sum(seen)
print(p2)
