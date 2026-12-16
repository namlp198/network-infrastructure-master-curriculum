"""LAB-04-02 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 plancheck.py plan.json
"""
import ipaddress
import itertools
import json
import sys

VERSIONS = ("ipv4", "ipv6")


def check(plan: dict, headroom: float = 0.3) -> list:
    out = []
    sites = plan["sites"]
    for (a, sa), (b, sb) in itertools.combinations(sites.items(), 2):
        for v in VERSIONS:
            if ipaddress.ip_network(sa[v]).overlaps(ipaddress.ip_network(sb[v])):
                out.append(f"site-overlap: {a} {b} {v}")
    for site, data in sites.items():
        seen, vlans = [], set()
        for s in data["subnets"]:
            who = f"{site}/{s['name']}"
            if s["vlan"] in vlans:
                out.append(f"duplicate-vlan: {who} {s['vlan']}")
            vlans.add(s["vlan"])
            for v in VERSIONS:
                if v not in s:
                    out.append(f"missing: {who} {v}")
                    continue
                net = ipaddress.ip_network(s[v])
                total = ipaddress.ip_network(data[v])
                if not net.subnet_of(total):
                    out.append(f"outside-site: {who} {net}")
                if any(net.version == o.version and net.overlaps(o) for o in seen):
                    out.append(f"overlap: {who} {net}")
                seen.append(net)
                if v == "ipv4" and net.num_addresses - 2 < s["hosts"] * (1 + headroom):
                    out.append(f"too-small: {who} {net}")
                if v == "ipv6" and net.prefixlen != 64:
                    out.append(f"v6-not-64: {who} {net}")
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        problems = check(json.load(f))
    print("\n".join(problems) or "ĐẠT")
    sys.exit(bool(problems))
