"""32 Road Networks: nearest-hub shortest paths by multi-source Dijkstra.

For each map every hub is pushed into one heap at distance zero and the map
is settled once, so each node gets its distance to its nearest hub. Heap
entries and roads are packed into single integers (distance << 13 | node),
which keeps the hot loops free of tuple allocation; distances are kept
packed too, so an outdated heap entry is dropped with one comparison.
Pure standard library.
"""

import os
from _heapq import heapify, heappop, heappush

SHIFT = 13
MASK = (1 << SHIFT) - 1
INF = 1 << 62


def solve(data):
    sh = SHIFT
    mask = MASK
    nums = list(map(int, data))
    p = 0
    maps = nums[p]
    p += 1
    out = []
    for _ in range(maps):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3

        # Adjacency: one packed road (length << 13 | target) per list slot.
        adj = [[] for _ in range(n)]
        hubs = nums[p:p + s]
        p += s
        end = p + 3 * m
        it = iter(nums[p:end])
        for u, v, w in zip(it, it, it):
            adj[u].append((w << SHIFT) | v)
        p = end

        # Multi-source Dijkstra over packed (distance << 13 | node) entries.
        dist = [INF] * n
        heap = []
        for u in hubs:
            if dist[u]:
                dist[u] = u
                heap.append(u)
        heapify(heap)
        push = heappush
        pop = heappop
        count = 0
        total = 0
        while heap:
            e = pop(heap)
            v = e & mask
            if e != dist[v]:
                continue
            d = e >> sh
            count += 1
            total += d
            for f in adj[v]:
                nd = d + (f >> sh)
                u = f & mask
                ne = (nd << sh) | u
                if ne < dist[u]:
                    dist[u] = ne
                    push(heap, ne)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read().split()
        text = solve(data)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w",
                  encoding="utf-8", newline="\n") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
