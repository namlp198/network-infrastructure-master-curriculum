"""LAB-01-02 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: cat ping-*.txt | python3 pingfit.py [số lần serialize mỗi chiều]
"""
import re
import sys


def parse_ping(text: str) -> dict:
    out = {}
    for size, rtt in re.findall(r"^(\d+) bytes from .*time=([\d.]+) ms", text, re.M):
        out.setdefault(int(size), []).append(float(rtt))
    return out


def fit(samples: dict) -> tuple:
    if len(samples) < 2:
        raise ValueError("cần ít nhất hai kích thước gói")
    xs = list(samples)
    ys = [min(samples[x]) for x in xs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return slope, my - slope * mx


def rate_mbps(slope: float, serializations: int = 1) -> float:
    # mỗi byte thêm vào: 8 bit, serialize `serializations` lần ở mỗi chiều, hai chiều
    return 16 * serializations / (slope * 1000)


if __name__ == "__main__":
    slope, intercept = fit(parse_ping(sys.stdin.read()))
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(f"slope={slope * 1000:.4f} µs/byte  RTT0={intercept:.3f} ms  rate≈{rate_mbps(slope, n):.2f} Mbit/s")
