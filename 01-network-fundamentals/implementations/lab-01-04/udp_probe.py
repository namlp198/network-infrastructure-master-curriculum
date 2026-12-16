#!/usr/bin/env python3
"""Gửi/nhận luồng UDP có số thứ tự và timestamp (cho sẵn).

    python3 udp_probe.py recv 5201 ket-qua.csv
    python3 udp_probe.py send 10.10.1.2 5201 --mbps 8 --seconds 5 [--size 1200]

Tệp CSV: seq,send_ns,recv_ns. Dòng đầu "# sent=N" do bên nhận ghi (bên gửi báo ở gói kết thúc).
Đồng hồ hai máy không cần đồng bộ: jitter chỉ dùng hiệu số. Trễ một chiều tuyệt đối thì KHÔNG đo được.
"""
import argparse
import socket
import struct
import time

HDR = struct.Struct("!IQ")
END = 0xFFFFFFFF


def send(host, port, mbps, seconds, size):
    family, _, _, _, addr = socket.getaddrinfo(host, port, type=socket.SOCK_DGRAM)[0]
    s = socket.socket(family, socket.SOCK_DGRAM)
    interval = size * 8 / (mbps * 1e6)
    total = int(seconds / interval)
    start = time.monotonic()
    for seq in range(total):
        while (wait := start + seq * interval - time.monotonic()) > 0:
            time.sleep(wait)
        s.sendto(HDR.pack(seq, time.monotonic_ns()).ljust(size, b"\0"), addr)
    for _ in range(20):  # nhắc lại vì gói kết thúc cũng có thể mất
        time.sleep(0.1)
        s.sendto(HDR.pack(END, total), addr)
    print(f"đã gửi {total} gói {size} byte, {mbps} Mbit/s (payload UDP)")


def recv(port, path):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4 * 1024 * 1024)
    s.bind(("0.0.0.0", port))
    rows = []
    while True:
        data = s.recv(65535)
        now = time.monotonic_ns()
        seq, sent = HDR.unpack_from(data)
        if seq == END:
            break
        rows.append(f"{seq},{sent},{now}\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# sent={sent}\n")
        f.writelines(rows)
    print(f"nhận {len(rows)}/{sent} gói → {path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("recv")
    r.add_argument("port", type=int)
    r.add_argument("csv")
    t = sub.add_parser("send")
    t.add_argument("host")
    t.add_argument("port", type=int)
    t.add_argument("--mbps", type=float, default=1.0)
    t.add_argument("--seconds", type=float, default=5.0)
    t.add_argument("--size", type=int, default=1200)
    a = ap.parse_args()
    if a.cmd == "recv":
        recv(a.port, a.csv)
    else:
        send(a.host, a.port, a.mbps, a.seconds, a.size)
