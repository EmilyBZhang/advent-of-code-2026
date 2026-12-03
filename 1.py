import math
import sys
from collections import Counter

mc = [x[0] for x in Counter(map(int, sys.stdin.readlines())).most_common()]
print(math.prod(mc[:3]))
print(math.prod(mc[-3:]))
