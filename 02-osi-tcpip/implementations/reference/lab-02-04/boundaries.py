"""LAB-02-04 — lời giải tham khảo: cho thấy TCP không giữ ranh giới, UDP thì giữ.

Dùng: python3 boundaries.py server <ip>   |   python3 boundaries.py client <ip>
"""
import socket
import sys
import time

PORT, SIZES = 5300, [10, 10, 10, 5000, 10]


def server(host):
    tcp = socket.create_server((host, PORT))
    udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp.bind((host, PORT))
    udp.settimeout(10)
    conn, _ = tcp.accept()
    time.sleep(0.5)  # để dữ liệu dồn lại trong bộ đệm nhận
    got = []
    while chunk := conn.recv(4096):
        got.append(len(chunk))
    print("TCP recv:", got)
    print("UDP recvfrom:", [len(udp.recvfrom(65535)[0]) for _ in SIZES])


def client(host):
    udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    with socket.create_connection((host, PORT)) as tcp:
        for n in SIZES:
            tcp.sendall(bytes(n))
            udp.sendto(bytes(n), (host, PORT))
    print("đã gửi:", SIZES)


if __name__ == "__main__":
    {"server": server, "client": client}[sys.argv[1]](sys.argv[2])
