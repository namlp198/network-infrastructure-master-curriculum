"""LAB-03-05 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import zlib

_FIELDS = {"layer2": (0, 1), "layer2+3": (0, 1, 2, 3), "layer3+4": (2, 3, 4, 5)}


def pick(flow: tuple, policy: str, links: int) -> int:
    if policy not in _FIELDS:
        raise ValueError(f"policy không hỗ trợ: {policy}")
    key = "|".join(str(flow[i]) for i in _FIELDS[policy])
    return zlib.crc32(key.encode()) % links


def spread(flows: list, policy: str, links: int) -> list:
    out = [0] * links
    for f in flows:
        out[pick(f, policy, links)] += 1
    return out
