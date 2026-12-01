from utils import input_file, print_results
from collections import deque, defaultdict
from typing import Callable, Iterator
from functools import cache

with input_file(11) as f:
    lines = [line.strip().split(": ") for line in f.readlines()]
    devices = defaultdict(list)
    devices.update({
        d: [output.strip() for output in outputs.split()]
        for d, outputs in lines
    })

# print(devices)

def bfs(start: str, target_condition: Callable[[str, list[str]], bool]) -> list[list[str]]:
    current = start
    q = deque([(current, [])])
    seen = set()

    paths = []

    while q:
        item, path = q.popleft()
        if target_condition(item, path):
            paths.append([*path, item])
            continue

        for child in devices[item]:
            if child in seen:
                continue
            q.append((child, [*path, item]))
        seen.add(item)
    return paths

required_devices = {"fft", "dac"}

@cache
def dfs(current: str, target: str, required: int) -> list[list[str]]:
    if current == target and required == 2:
        return 1
    
    total = 0
    for child in devices[current]:
        total += dfs(child, target, required + (1 if child in required_devices else 0))
    return total

p1 = len(bfs("you", lambda n, _: n == "out"))

# srv_to_fft_paths = dfs("svr", "fft")
# fft_to_dac_paths = dfs("fft",  "dac")
# dac_to_out_paths = dfs("dac", "out")

p2 = dfs("svr", "out", 0) 

print_results(p1, p2)
