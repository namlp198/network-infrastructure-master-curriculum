"""LAB-05-02 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import heapq


def spf(links: list, root: str) -> dict:
    graph = {}
    for a, b, ab, ba in links:
        graph.setdefault(a, []).append((b, ab))
        graph.setdefault(b, []).append((a, ba))
    best, hops, heap, done = {root: 0}, {root: set()}, [(0, root)], set()
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        for v, c in graph.get(u, []):
            nh = {v} if u == root else hops[u]
            if v not in best or d + c < best[v]:
                best[v], hops[v] = d + c, set(nh)
                heapq.heappush(heap, (d + c, v))
            elif d + c == best[v]:
                hops[v] |= nh
    return {n: (best[n], sorted(hops[n])) for n in best if n != root}
