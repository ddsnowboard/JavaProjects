import sys
from functools import reduce
from collections import Counter

TOP_N = 3

c = Counter(int(l.strip()) for l in sys.stdin)
uncommon = [i[0] for i in c.most_common()][-3:]
print(reduce(lambda x, y: x * y, uncommon))

