from utils import input_file, print_results
from itertools import product
from collections import defaultdict, Counter

with input_file(2) as f:
    inp = f.readlines()

sample = "roygbvroygbv"
distance_map = defaultdict(int)
for a, b in product("roygbv", repeat=2):
    ai = sample.index(a)
    bi = sample.index(b, ai + 1)
    distance_map[(a, b)] = bi - ai

# print(distance_map)

def solve1(instructions: str) -> int:
    current = "r"
    total = 0
    for i in instructions:
        pair = (current, i)
        total += distance_map[pair]
        current = i
    return total

def best_max(c: str, options: str) -> str:
    cn, score = "", -1
    for s in options:
        if distance_map[(c, s)] > score:
            cn, score = s, distance_map[(c, s)]
    return cn

def solve2(instructions: str) -> int:
    search = best_max("r", instructions)
    c = Counter(instructions)
    newinst = ""
    while c.total():
        # print(search, c)
        sc = c.pop(search)
        newinst += search * sc
        search = best_max(search, "".join(c.keys()))
    # print(newinst)
    return solve1(newinst)


for line in inp:
    print(solve1(line.strip()))
    print(solve2(line.strip()))
    print()

