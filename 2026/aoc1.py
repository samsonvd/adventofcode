from collections import Counter
from functools import reduce
from operator import mul

from utils import input_file, print_results

with input_file(1) as f:
    inp = map(int, f.readlines())

freq = Counter(inp)

top3 = [e[0] for e in freq.most_common(3)]
bottom3 = [e[0] for e in freq.most_common()[:-4:-1]]  # n least common elements

p1 = reduce(mul, top3)
p2 = reduce(mul, bottom3)
print_results(p1, p2)
