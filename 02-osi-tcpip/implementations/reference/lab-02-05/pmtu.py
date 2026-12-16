"""LAB-02-05 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng (Linux): python3 pmtu.py <IP đích>
"""
import re
import subprocess
import sys


def mss(mtu: int, ipv6: bool = False) -> int:
    return mtu - (60 if ipv6 else 40)


def ping_size(mtu: int, ipv6: bool = False) -> int:
    return mtu - (48 if ipv6 else 28)


def find_pmtu(probe, lo: int = 1280, hi: int = 9000) -> int:
    if not probe(lo):
        raise ValueError(f"không qua được cả {lo} byte")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if probe(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def reported_mtu(text: str):
    m = re.search(r"(?:Frag needed.*?|too big:\s*|too long, )mtu\s*=\s*(\d+)", text)
    return int(m.group(1)) if m else None


if __name__ == "__main__":
    host = sys.argv[1]
    v6 = ":" in host
    probe = lambda m: subprocess.run(["ping", "-M", "do", "-c", "1", "-W", "1", "-s", str(ping_size(m, v6)), host],
                                     capture_output=True).returncode == 0
    mtu = find_pmtu(probe)
    print(f"PMTU {mtu}, MSS {mss(mtu, v6)}")
