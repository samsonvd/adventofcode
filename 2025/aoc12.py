from utils import input_file, print_results
from collections import Counter

with input_file(12) as f:
    *b, r = f.read().split("\n\n")
    boxes = ["\n".join(bx.splitlines()[1:]) for bx in b]
    rs = [tuple(line.split(":")) for line in r.splitlines()]
    requirements = [
        (tuple(map(int, a.split("x"))), tuple(map(int, b.split()))) for a, b in rs
    ]

possible = []

for req, idxs in requirements:
    w, h = req
    available_area = w * h

    used_area = 0
    for idx, n in enumerate(idxs):
        used_area += Counter(boxes[idx])["#"] * n

    if used_area <= available_area:
        possible.append((req, idxs))

# print(possible)
print_results(len(possible))
