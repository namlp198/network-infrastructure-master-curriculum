"""LAB-05-06 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress


def check(routes: list, source: str, in_if: str) -> bool:
    addr = ipaddress.ip_address(source)
    matches = [(ipaddress.ip_network(p).prefixlen, i) for p, i in routes if addr in ipaddress.ip_network(p)]
    return bool(matches) and max(matches, key=lambda m: m[0])[1] == in_if


def forward(routes: list, oifs: dict, source: str, group: str, in_if: str) -> list:
    if ipaddress.ip_address(group) in ipaddress.ip_network("224.0.0.0/24") or not check(routes, source, in_if):
        return []
    return sorted(oifs.get(group, set()) - {in_if})
