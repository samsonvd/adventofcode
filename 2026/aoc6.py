from collections import defaultdict, deque
from operator import pos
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

# --- part 2 ---

def arrange_grid():
    corner = next(n for n in nodes if len(edges[n]) == 2)
    right, down = sorted(edges[corner])
    pos = {corner: (0, 0), right: (1, 0), down: (0, 1)}
    top, second = [corner, right], [down]

    # Rows 0 and 1: complete squares along the top edge
    while True:
        a, b = top[-1], second[-1]                   # (x,0) and (x-1,1)
        (sq,) = (edges[a] & edges[b]) - {top[-2]}        # (x,1)
        pos[sq] = (len(second), 1)
        second.append(sq)
        rest = edges[a] - pos.keys()                   # (x+1,0), if any
        if not rest:
            break
        (nxt,) = rest
        pos[nxt] = (len(top), 0)
        top.append(nxt)

    # Remaining rows: each light's only unplaced neighbour is directly below it
    row, y = second, 1
    while True:
        new = []
        for x, n in enumerate(row):
            rest = edges[n] - pos.keys()
            if not rest:
                return pos
            (m,) = rest
            pos[m] = (x, y + 1)
            new.append(m)
        row, y = new, y + 1

positions = arrange_grid()

print(1, positions[1])
print(2, positions[2])
print(3, positions[3])



# ---
print_results(p1, None)