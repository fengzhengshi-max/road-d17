import os
from _heapq import heappush, heappop


def solve(data):
    # One C-level pass over every integer in the file.
    nums = list(map(int, data.split()))
    pos = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        # Roads are packed into one int: (w << 13) | v, since v < 5000 < 8192.
        it = iter(nums[pos:pos + 3 * m])
        pos += 3 * m
        if m > 6 * n * n:
            # Dense map: many parallel roads. Keep only the shortest road
            # between each pair, so Dijkstra scans at most n*n roads.
            best = [1000001] * (n * n)
            for u, v, w in zip(it, it, it):
                idx = u * n + v
                if w < best[idx]:
                    best[idx] = w
            for u in range(n):
                row = adj[u]
                base = u * n
                for v in range(n):
                    w = best[base + v]
                    if w != 1000001:
                        row.append((w << 13) | v)
        else:
            for u, v, w in zip(it, it, it):
                adj[u].append((w << 13) | v)
        # dist[v] = -1 while unreached; a small cached int, no big INF.
        dist = [-1] * n
        for h in hubs:
            dist[h] = 0
        # Heap entries are packed too: (distance << 13) | node. Every hub
        # starts at distance 0, so the sorted hub list is already a heap.
        heap = sorted(hubs)
        count = 0
        total = 0
        while heap:
            e = pop(heap)
            u = e & 8191
            d = e >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for p in adj[u]:
                v = p & 8191
                nd = d + (p >> 13)
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(result)


main()
