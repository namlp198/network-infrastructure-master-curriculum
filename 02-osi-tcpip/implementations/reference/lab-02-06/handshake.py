"""LAB-02-06 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: echo "0.101 0.205 0.309" | python3 handshake.py <RTT ms>
"""
import sys


def rtts(line: str, rtt_ms: float) -> dict:
    connect, appconnect, start = (float(x) * 1000 for x in line.split())
    return {"tcp": round(connect / rtt_ms), "tls": round((appconnect - connect) / rtt_ms),
            "request": round((start - appconnect) / rtt_ms)}


def expected_rtts(protocol: str, resumed: bool = False, early_data: bool = False) -> int:
    if early_data and not resumed:
        raise ValueError("early data cần phiên nối lại")
    full = {"tls1.2": 3, "tls1.3": 2, "quic": 1}[protocol]
    if protocol == "tls1.2" and resumed:
        full -= 1
    return full - 1 if early_data and protocol != "tls1.2" else full


if __name__ == "__main__":
    print(rtts(sys.stdin.read(), float(sys.argv[1])))
