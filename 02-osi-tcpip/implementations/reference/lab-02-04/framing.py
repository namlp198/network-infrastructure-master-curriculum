"""LAB-02-04 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import struct


def encode(payload: bytes) -> bytes:
    return struct.pack("!I", len(payload)) + payload


class Decoder:
    def __init__(self, max_size: int = 1_000_000):
        self.buf, self.max_size = bytearray(), max_size

    def feed(self, chunk: bytes) -> list:
        self.buf += chunk
        out = []
        while len(self.buf) >= 4:
            n = struct.unpack_from("!I", self.buf)[0]
            if n > self.max_size:
                raise ValueError(f"bản tin {n} byte vượt giới hạn")
            if len(self.buf) < 4 + n:
                break
            out.append(bytes(self.buf[4:4 + n]))
            del self.buf[:4 + n]
        return out
