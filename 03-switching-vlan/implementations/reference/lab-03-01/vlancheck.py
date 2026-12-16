"""LAB-03-01 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: ip netns exec nilab-sw bridge -j vlan show | python3 vlancheck.py plan.json
"""
import json
import sys


def load(text: str) -> dict:
    out = {}
    for port in json.loads(text):
        vlans = out.setdefault(port["ifname"], {})
        for e in port.get("vlans", []):
            for vid in range(e["vlan"], e.get("vlanEnd", e["vlan"]) + 1):
                vlans[vid] = set(e.get("flags", []))
    return out


def check(plan: dict, actual: dict) -> list:
    out = []
    for port, want in plan.items():
        if port not in actual:
            out.append(f"missing-port: {port}")
            continue
        have = actual[port]
        access = want.get("access")
        wanted = [access] if access is not None else want["tagged"]
        for vid in wanted:
            if vid not in have:
                out.append(f"missing-vlan: {port} {vid}")
                continue
            untagged = "Egress Untagged" in have[vid]
            if untagged != (access is not None):
                out.append(f"tagging: {port} {vid}")
        pvid = next((vid for vid, flags in have.items() if "PVID" in flags), None)
        if pvid is not None and pvid != access:
            out.append(f"wrong-pvid: {port} {pvid}")
        for vid in have:
            if vid not in wanted:
                out.append(f"{'default-vlan' if vid == 1 else 'extra-vlan'}: {port} {vid}")
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        problems = check(json.load(f), load(sys.stdin.read()))
    print("\n".join(problems) or "ĐẠT")
    sys.exit(bool(problems))
