from collections import Counter
from math import prod
with open("input.txt") as f:
    print(prod((a[0] for a in Counter([int(x) for x in f]).most_common(3))))
