from utils import input_file, print_results
from operator import le, ge
from itertools import combinations

Coord = tuple[int, int]

with input_file(9) as f:
    coords = [tuple(map(int, line.strip().split(","))) for line in f.readlines()]

tl = tr = bl = br = None


def best_comp(t: Coord | None, c: Coord, acomp, bcomp) -> Coord:
    if t is None:
        return c

    ta, tb = t
    ca, cb = c
    if acomp(ca, ta) and bcomp(cb, tb):
        return c
    return t


def area(a: Coord, b: Coord) -> int:
    ay, ax = a
    by, bx = b
    return abs((ay - by + 1) * (ax - bx + 1))


p1 = 0
debug = {}

for c1, c2 in combinations(coords, 2):
    ar = area(c1, c2)
    debug[frozenset((c1, c2))] = ar
    p1 = max(p1, ar)


print_results(p1, None)
# print(debug)
