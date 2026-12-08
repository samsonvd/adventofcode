from math import sqrt, ceil
from utils import input_file, print_results

with input_file(8) as f:
    seed, start, length = [line.split(":")[1] for line in f.readlines()]
    seed = seed.strip()
    start = int(start)
    length = int(length)

print(seed, start, length)

# N: steps
# s: length of the seed
# total length of the string after N steps is
#   L(N) = s + (N(N+1) // 2)

# if we have a location i, we want to know how many steps were needed
# i <= L(N)
# i <= s + (N(N+1)//2)
# 2(i - s) <= N(N+1)
# 0 <= N^2 + N - 2(i - s)
# with the quadratic formula:
#   N = ceil(-1 + sqrt(1 + 8(i - s)) / 2)

def pass_len(N: int, s: str) -> int:
    return len(s) + (N * (N + 1) // 2)

def steps_to(i: int, s: str) -> int:
    return ceil((-1 + sqrt(1 + 8 * (i - len(s)))) / 2)

# now iterate backwards to find the original character
def find_original(seed: str, i: int) -> str:
    while i > len(seed):
        steps = steps_to(i, seed)
        i = steps + pass_len(steps, seed) - i

    return seed[i-1]


def solve(seed: str, password: tuple[int, int]) -> str:
    start_pos, l = password
    res = ""
    for char in range(start_pos, start_pos + l):
        res += find_original(seed, char)
    return res


p1 = solve(seed, (start, length))
p2 = solve(seed, (start + 100000000000000, length))

print_results(p1, p2)