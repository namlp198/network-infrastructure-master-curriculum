"""LAB-03-04 — lời giải tham khảo. Chỉ xem sau khi tự làm."""


def spanning_tree(bridges: dict, links: list) -> tuple:
    bid = {n: (prio, mac.lower()) for n, (prio, mac) in bridges.items()}
    root = min(bid, key=bid.get)
    ends = []  # (bridge, cổng, bridge đối diện, cổng đối diện, cost)
    for a, pa, b, pb, cost in links:
        ends += [(a, pa, b, pb, cost), (b, pb, a, pa, cost)]
    cost_to = {n: float("inf") for n in bridges}
    cost_to[root] = 0
    for _ in bridges:  # Bellman-Ford
        for me, _p, other, _q, cost in ends:
            cost_to[me] = min(cost_to[me], cost_to[other] + cost)
    root_port = {}
    for n in bridges:
        if n != root:
            best = min((cost_to[o] + c, bid[o], q, p) for me, p, o, q, c in ends if me == n)
            root_port[n] = best[3]
    roles = {}
    for me, p, other, q, _c in ends:
        mine, theirs = (cost_to[me], bid[me], p), (cost_to[other], bid[other], q)
        if root_port.get(me) == p:
            roles[me, p] = "root"
        elif mine < theirs:
            roles[me, p] = "designated"
        else:
            roles[me, p] = "backup" if me == other else "alternate"
    return root, roles
