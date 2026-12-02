import math
from collections import Counter

with open("input.txt") as file:
    lines = [line.rstrip() for line in file]

    counter = Counter(lines)

    most_common = [int(c[0]) for c in counter.most_common(3)]
    least_common = [int(c[0]) for c in counter.most_common()[-3:]]

    print(f"Most common: {most_common}")
    print(f"Multiplied : {math.prod(most_common)}")

    print(f"Least common: {least_common}")
    print(f"Multiplied : {math.prod(least_common)}")
