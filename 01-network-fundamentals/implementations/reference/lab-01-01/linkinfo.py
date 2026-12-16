"""LAB-01-01 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 linkinfo.py a.txt b.txt 1000      (a.txt, b.txt là output của ethtool)
"""
import re
import sys


def parse_ethtool(text: str) -> dict:
    def field(name):
        m = re.search(rf"^\s*{name}:\s*(.+?)\s*$", text, re.M)
        return m.group(1) if m else ""

    speed = re.match(r"(\d+)Mb/s", field("Speed"))
    onoff = {"on": True, "off": False, "yes": True, "no": False}
    return {
        "speed_mbps": int(speed.group(1)) if speed else None,
        "duplex": {"Full": "full", "Half": "half"}.get(field("Duplex")),
        "autoneg": onoff.get(field("Auto-negotiation")),
        "link": onoff.get(field("Link detected")),
    }


def diagnose(a: dict, b: dict, expected_mbps: int) -> list:
    ends = (("A", a), ("B", b))
    down = [f"link-down: đầu {n}" for n, e in ends if not e["link"]]
    if down:
        return down
    out = []
    speeds = [e["speed_mbps"] for _, e in ends if e["speed_mbps"]]
    if speeds and min(speeds) < expected_mbps:
        out.append(f"speed: {min(speeds)} Mb/s, kỳ vọng {expected_mbps}")
    out += [f"duplex-half: đầu {n}" for n, e in ends if e["duplex"] == "half"]
    if a["duplex"] and b["duplex"] and a["duplex"] != b["duplex"]:
        out.append("duplex-mismatch: hai đầu khác duplex")
    if a["autoneg"] is not None and b["autoneg"] is not None and a["autoneg"] != b["autoneg"]:
        out.append("autoneg-mismatch: một đầu ép tay, một đầu tự thương lượng")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    ends = [parse_ethtool(open(p, encoding="utf-8").read()) for p in sys.argv[1:3]]
    print("\n".join(diagnose(*ends, int(sys.argv[3]))) or "Không phát hiện vấn đề")
