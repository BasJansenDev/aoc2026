import math
from collections import defaultdict


def main(part1):
    input = open('input').read().split('\n')
    occurrences = defaultdict(lambda: 0)
    for i in input:
        occurrences[i] += 1
    return math.prod([int(x) for x in sorted(occurrences, key=occurrences.get, reverse=part1)[:3]])

print(main(True))
print(main(False))