"""Đặc tả nghiệm thu LAB-02-02. Bạn viết tcpanalyze.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_tcpanalyze
analyze(packets) với packets = [(timestamp, frame), ...] của ĐÚNG MỘT kết nối TCP trên IPv4 -> dict:
  client, server          "ip:port"; client là bên gửi SYN không kèm ACK
  mss, wscale             {"client": int|None, "server": int|None}, lấy từ SYN / SYN-ACK
  handshake_rtt_ms        từ SYN đầu tiên đến SYN-ACK
  bytes                   {"client": n, "server": n}: byte dữ liệu KHÁC NHAU (không đếm gửi lại)
  retransmissions         số segment có dữ liệu mà toàn bộ khoảng seq đã thấy trước đó
  zero_windows            số segment không phải RST có window = 0
  close                   "rst" nếu có RST, "fin" nếu cả hai bên gửi FIN, ngược lại "open"
Không cần xử lý số thứ tự quay vòng.
"""
import struct
import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / "00-lab-tooling/implementations/common"))
import pktbuild as pb  # noqa: E402

import tcpanalyze as t  # noqa: E402

C, S = ("10.0.0.1", 40000), ("10.0.0.2", 80)
BITS = {"F": 1, "S": 2, "R": 4, "P": 8, "A": 16}


def seg(src, dst, seq, ack, flags, data=b"", window=65535, mss=None, wscale=None):
    opts = b""
    if mss is not None:
        opts += struct.pack("!BBH", 2, 4, mss)
    if wscale is not None:
        opts += struct.pack("!BBBB", 1, 3, 3, wscale)
    head = struct.pack("!HHIIBBHHH", src[1], dst[1], seq, ack, (5 + len(opts) // 4) << 4,
                       sum(BITS[f] for f in flags), window, 0, 0)
    return pb.ether("02:00:00:00:00:02", "02:00:00:00:00:01", 0x0800,
                    pb.ipv4(src[0], dst[0], 6, head + opts + data))


def session(extra=(), ending=None):
    frames = [seg(C, S, 100, 0, "S", mss=1460, wscale=7),
              seg(S, C, 500, 101, "SA", mss=1400),
              seg(C, S, 101, 501, "A"),
              seg(C, S, 101, 501, "PA", b"x" * 300),
              seg(S, C, 501, 401, "PA", b"y" * 1000)]
    frames += list(extra)
    frames += ending if ending is not None else [seg(C, S, 401, 1501, "FA"), seg(S, C, 1501, 402, "FA"),
                                                  seg(C, S, 402, 1502, "A")]
    return [(1.0 + i * 0.005, f) for i, f in enumerate(frames)]


class Tcp(unittest.TestCase):
    def test_basic_session(self):
        r = t.analyze(session())
        self.assertEqual((r["client"], r["server"]), ("10.0.0.1:40000", "10.0.0.2:80"))
        self.assertEqual(r["mss"], {"client": 1460, "server": 1400})
        self.assertEqual(r["wscale"], {"client": 7, "server": None})
        self.assertAlmostEqual(r["handshake_rtt_ms"], 5.0, places=3)
        self.assertEqual(r["bytes"], {"client": 300, "server": 1000})
        self.assertEqual((r["retransmissions"], r["zero_windows"], r["close"]), (0, 0, "fin"))

    def test_retransmission_and_zero_window(self):
        r = t.analyze(session(extra=[seg(S, C, 501, 401, "PA", b"y" * 1000),
                                     seg(C, S, 401, 1501, "A", window=0)]))
        self.assertEqual((r["retransmissions"], r["zero_windows"]), (1, 1))
        self.assertEqual(r["bytes"]["server"], 1000)

    def test_reset_and_open(self):
        self.assertEqual(t.analyze(session(ending=[seg(S, C, 1501, 401, "R", window=0)]))["close"], "rst")
        r = t.analyze(session(ending=[]))
        self.assertEqual((r["close"], r["zero_windows"]), ("open", 0))


if __name__ == "__main__":
    unittest.main()
