"""LAB-01-03 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 goodput.py <link Mbit/s> [ket-qua-iperf3.json]
"""
import json
import sys


def payload(mtu=1500, ipv6=False, udp=False, timestamps=True) -> int:
    l4 = 8 if udp else 20 + (12 if timestamps else 0)
    return mtu - (40 if ipv6 else 20) - l4


def efficiency(mtu=1500, ipv6=False, udp=False, timestamps=True, vlan=False, emulated=False) -> float:
    wire = mtu + (14 if emulated else 38) + (4 if vlan else 0)
    return payload(mtu, ipv6, udp, timestamps) / wire


def goodput_mbps(link_mbps: float, **kw) -> float:
    return link_mbps * efficiency(**kw)


if __name__ == "__main__":
    link = float(sys.argv[1])
    print(f"Lý thuyết TCP/IPv4: Ethernet {goodput_mbps(link):.1f}, netem {goodput_mbps(link, emulated=True):.1f} Mbit/s")
    if len(sys.argv) > 2:
        with open(sys.argv[2], encoding="utf-8") as f:
            got = json.load(f)["end"]["sum_received"]["bits_per_second"] / 1e6
        print(f"Đo được: {got:.1f} Mbit/s = {got / link:.1%} tốc độ link")
