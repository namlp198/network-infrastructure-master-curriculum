"""LAB-05-01 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress


def fib(routes: list) -> dict:
    out = {}
    for r in routes:
        best = out.get(r["prefix"])
        key = (r["ad"], r["metric"])
        if best is None or key < (best[0]["ad"], best[0]["metric"]):
            out[r["prefix"]] = [r]
        elif key == (best[0]["ad"], best[0]["metric"]):
            best.append(r)
    return out


def lookup(routes: list, dst: str, depth: int = 0) -> list:
    addr = ipaddress.ip_address(dst)
    table = fib(routes)
    matches = [p for p in table
               if (n := ipaddress.ip_network(p)).version == addr.version and addr in n]
    if depth > 8 or not matches:
        return []
    out = set()
    for r in table[max(matches, key=lambda p: ipaddress.ip_network(p).prefixlen)]:
        if r["via"] is None:
            out.add((dst, r["dev"]))
        elif r["via"] != "blackhole":
            out.update(lookup(routes, r["via"], depth + 1))
    return sorted(out)
