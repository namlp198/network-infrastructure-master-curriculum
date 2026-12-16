#!/usr/bin/env python3
"""Luồng UDP có số thứ tự, dùng để đo gián đoạn, trễ, jitter.

    python3 udpflow.py echo <port>                                  # phản hồi
    python3 udpflow.py send <đích> <port> [--pps 100] [--seconds 10]
                        [--size 100] [--tos 0xb8] [--csv rtt.csv]
    python3 udpflow.py sink <port>                                  # nhận TCP rồi bỏ
    python3 udpflow.py bulk <đích> <port> [--streams 4] [--seconds 20]  # tải nền TCP
CSV: seq,send_time,rtt_ms (rtt rỗng = mất). Đo RTT nên không cần đồng bộ đồng hồ.
"""
import argparse
import select
import socket
import struct
import threading
import time

HDR = struct.Struct("!Id")


def echo(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("0.0.0.0", port))
    while True:
        data, peer = s.recvfrom(65535)
        s.sendto(data, peer)


def send(a):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.IPPROTO_IP, socket.IP_TOS, a.tos)
    s.setblocking(False)
    total, step = int(a.pps * a.seconds), 1 / a.pps
    sent, rtt, start = {}, {}, time.monotonic()
    seq = 0
    while True:
        now = time.monotonic()
        if seq < total and now >= start + seq * step:
            sent[seq] = now - start
            try:
                s.sendto(HDR.pack(seq, now).ljust(a.size, b"\0"), (a.host, a.port))
            except OSError:
                pass                        # mất route tạm thời cũng tính là mất gói
            seq += 1
            continue
        if seq >= total and now > start + a.seconds + 2:
            break
        wait = max(0, start + seq * step - now) if seq < total else 0.05
        if select.select([s], [], [], wait)[0]:
            try:
                data = s.recv(65535)
            except OSError:
                continue
            n, t = HDR.unpack(data[:HDR.size])
            rtt[n] = (time.monotonic() - t) * 1000
    if a.csv:
        with open(a.csv, "w", encoding="utf-8") as f:
            f.write("seq,send_time,rtt_ms\n")
            for n in range(total):
                f.write(f"{n},{sent[n]:.4f},{format(rtt[n], '.3f') if n in rtt else ''}\n")
    got = sorted(rtt.values())
    print(f"sent {total} received {len(got)}" + (f" rtt_ms median {got[len(got)//2]:.1f} max {got[-1]:.1f}" if got else ""))


def sink(port):
    srv = socket.create_server(("0.0.0.0", port))

    def drain(conn):
        with conn:
            while conn.recv(65536):
                pass

    while True:
        threading.Thread(target=drain, args=(srv.accept()[0],), daemon=True).start()


def bulk(a):
    end, done = time.monotonic() + a.seconds, []

    def stream():
        with socket.create_connection((a.host, a.port)) as s:
            while time.monotonic() < end:
                s.sendall(bytes(16384))
        done.append(1)

    threads = [threading.Thread(target=stream) for _ in range(a.streams)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"bulk: {len(done)} luồng đã chạy (tốc độ thật xem bằng `tc -s class show`)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("echo")
    e.add_argument("port", type=int)
    c = sub.add_parser("send")
    c.add_argument("host")
    c.add_argument("port", type=int)
    c.add_argument("--pps", type=float, default=100)
    c.add_argument("--seconds", type=float, default=10)
    c.add_argument("--size", type=int, default=100)
    c.add_argument("--tos", type=lambda x: int(x, 0), default=0)
    c.add_argument("--csv")
    k = sub.add_parser("sink")
    k.add_argument("port", type=int)
    b = sub.add_parser("bulk")
    b.add_argument("host")
    b.add_argument("port", type=int)
    b.add_argument("--streams", type=int, default=4)
    b.add_argument("--seconds", type=float, default=20)
    args = ap.parse_args()
    if args.cmd in ("echo", "sink"):
        {"echo": echo, "sink": sink}[args.cmd](args.port)
    else:
        {"send": send, "bulk": bulk}[args.cmd](args)
