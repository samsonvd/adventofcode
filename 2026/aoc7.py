import re
import sys
from collections import defaultdict
from functools import lru_cache
from typing import Literal
from z3 import z3

from utils import input_file, print_results

COORD_PATTERN = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
RELATIVE_PATTEN = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
BETWEEN_PATTERN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

type Point = tuple[int, int]
type LineType = tuple[Literal["coord", "rel", "between"], tuple[str | int, ...]]

LOCATIONS: dict[str, list[LineType]] = defaultdict(list)

def parse_line(line: str) -> tuple[str, LineType]:
    if m := re.match(COORD_PATTERN, line):
        loc, x, y = m.groups()
        return loc, ("coord", (int(x), int(y)))
    elif m := re.match(RELATIVE_PATTEN, line):
        loc, dx, dy, other = m.groups()
        return loc, ("rel", (other, int(dx), int(dy)))
    elif m := re.match(BETWEEN_PATTERN, line):
        loc, a, b = m.groups()
        return loc, ("between", (a, b))
    else:
        raise ValueError(f"Unknown line type: {line}")

with input_file(7) as f:
    for line in f:
        loc, val = parse_line(line.strip())
        LOCATIONS[loc].append(val)

class nullwriter():
    def write(self, *_):
        return None

@lru_cache(maxsize=None)
def resolve(loc: str, debug: bool = False) -> Point:
    out = sys.stdout if debug else nullwriter
    if loc not in LOCATIONS:
        return 0, 0
    t, *rest = LOCATIONS[loc][0]
    if t == "coord":
        print(f"{loc=} {rest[0]}", file=out)
        return rest[0]
    if t == "rel":
        other, dx, dy = rest[0]
        print(f"{loc=} {other}+({dx}, {dy})", file=out)
        x, y = resolve(other)
        res = x + dx, y + dy
        print(f"{loc=} ({x}, {y}) + ({dx}, {dy}) -> {res}", file=out)
        return res
    if t == "between":
        a, b = rest[0]
        print(f"{loc=} {a} --|-> {b}", file=out)
        ax, ay = resolve(a)
        bx, by = resolve(b)
        print(f"{loc=} {(ax, ay)} --|-> {(bx, by)}", file=out)
        res = (ax + bx) // 2, (ay + by) // 2
        print(f"{loc=} {res}", file=out)
        return res
    assert False


p1 = resolve("SHOVEL")


z = z3.Solver()
values = {}

def xy(variable: str) -> tuple[z3.ArithRef, z3.ArithRef]:
    return (
        values.setdefault(f"{variable}_x", z3.Real(f"{variable}_x")),
        values.setdefault(f"{variable}_y", z3.Real(f"{variable}_y")),
    )

for loc in LOCATIONS:
    for lt, rest in LOCATIONS[loc]:
        match lt:
            case "coord":
                x, y = rest
                vx, vy = xy(loc)
                z.add(vx == x, vy == y)
            case "rel":
                other, x, y = rest
                vx, vy = xy(loc)
                ox, oy = xy(other)
                z.add(ox + x == vx, oy + y == vy)
            case "between":
                a, b = rest
                ax, ay = xy(a)
                bx, by = xy(b)
                vx, vy = xy(loc)

                z.add(
                    (ax + bx) / 2 == vx,
                    (ay + by) / 2 == vy
                )

z.check()
model = z.model()

p1_validation = (model[values["SHOVEL_x"]], model[values["SHOVEL_y"]])
p2 = (model[values["X_x"]], model[values["X_y"]])

print_results(p1, p2)


"""
SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
"""
