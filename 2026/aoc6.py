from collections import defaultdict, deque
from typing import Generator

from utils import input_file, print_results

nodes = set()
edges = defaultdict(set)

with input_file(6) as f:
    for line in f:
        light, conns = line.split("-")
        light = int(light)
        conns = {int(conn) for conn in conns.split(",")}
        nodes |= {light, *conns}
        edges[light] |= conns
        for conn in conns:
            edges[conn] |= {light}


# at each iteration yield the depth of and the next layer
def bfs(start_nodes: list[int], edge_set: dict[int, set[int]]) -> Generator[set[int]]:
    q = deque((n, 0) for n in start_nodes)
    seen = set(start_nodes)
    while q:
        node, depth = q.popleft()
        new_nodes = edge_set[node] - seen
        yield new_nodes
        q.extend((n, depth + 1) for n in new_nodes)


distances: dict[int, int] = {n: 0 for n in nodes if len(edges[n]) < 4}
q = deque(distances)
while q:
    node = q.popleft()
    for neighbour in edges[node]:
        if neighbour not in distances:
            distances[neighbour] = distances[node] + 1
            q.append(neighbour)

p1 = max(distances, key=distances.get)

print_results(p1, None)