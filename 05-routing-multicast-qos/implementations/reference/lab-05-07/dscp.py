"""LAB-05-07 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import re


def value(name: str) -> int:
    n = name.upper()
    if n == "EF":
        return 46
    if m := re.fullmatch(r"CS([0-7])", n):
        return 8 * int(m[1])
    if m := re.fullmatch(r"AF([1-4])([1-3])", n):
        return 8 * int(m[1]) + 2 * int(m[2])
    raise ValueError(name)


def tos(name: str) -> int:
    return value(name) << 2


def read(packet: bytes) -> tuple:
    version = packet[0] >> 4
    byte = packet[1] if version == 4 else ((packet[0] & 0x0F) << 4) | (packet[1] >> 4)
    return byte >> 2, byte & 3


def pcp(dscp: int) -> int:
    return dscp >> 3
