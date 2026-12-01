from collections import defaultdict
from functools import reduce
import operator

def solution(part1=True):
    counts = defaultdict(lambda: 0)
    with open("day1_input.txt", "r") as f:
        for l in f.readlines():
            counts[int(l)] += 1
    return reduce(
        operator.mul,
        sorted(counts.keys(), key=lambda k: counts[k], reverse=part1)[:3]
    )

print(solution(part1=True))
print(solution(part1=False))

