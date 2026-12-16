"""LAB-05-04 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress

_ORIGIN = {"igp": 0, "egp": 1, "incomplete": 2}


def _better(a: dict, b: dict) -> bool:
    for ka, kb in ((-a["local_pref"], -b["local_pref"]), (len(a["as_path"]), len(b["as_path"])),
                   (_ORIGIN[a["origin"]], _ORIGIN[b["origin"]])):
        if ka != kb:
            return ka < kb
    if a["as_path"][:1] == b["as_path"][:1] and a["med"] != b["med"]:
        return a["med"] < b["med"]
    key = lambda p: (not p["ebgp"], p["igp_cost"], int(ipaddress.ip_address(p["router_id"])))
    return key(a) < key(b)


def best(paths: list) -> dict:
    out = paths[0]
    for p in paths[1:]:
        if _better(p, out):
            out = p
    return out


def permit(rules: list, prefix: str) -> bool:
    net = ipaddress.ip_network(prefix)
    for action, base, ge, le in rules:
        base = ipaddress.ip_network(base)
        if net.version != base.version or not net.subnet_of(base):
            continue
        low = ge if ge is not None else base.prefixlen
        high = le if le is not None else (net.max_prefixlen if ge is not None else base.prefixlen)
        if low <= net.prefixlen <= high:
            return action == "permit"
    return False
