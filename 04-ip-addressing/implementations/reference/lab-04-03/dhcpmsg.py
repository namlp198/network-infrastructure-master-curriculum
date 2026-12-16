"""LAB-04-03 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import socket
import struct

_TYPES = {1: "discover", 2: "offer", 3: "request", 4: "decline", 5: "ack", 6: "nak", 7: "release", 8: "inform"}


def parse(data: bytes) -> dict:
    if len(data) < 240 or data[236:240] != b"\x63\x82\x53\x63":
        raise ValueError("không phải bản tin DHCP")
    out = {"xid": struct.unpack("!I", data[4:8])[0], "chaddr": ":".join(f"{b:02x}" for b in data[28:34]),
           "yiaddr": socket.inet_ntoa(data[16:20]), "giaddr": socket.inet_ntoa(data[24:28]),
           "type": None, "options": {}}
    ips = lambda b: [socket.inet_ntoa(b[i:i + 4]) for i in range(0, len(b) - 3, 4)]
    pos = 240
    while pos < len(data) and data[pos] != 255:
        if data[pos] == 0:
            pos += 1
            continue
        code, length = data[pos], data[pos + 1]
        value = data[pos + 2:pos + 2 + length]
        pos += 2 + length
        opts = out["options"]
        if code == 53:
            out["type"] = _TYPES.get(value[0])
        elif code == 1:
            opts["mask"] = ips(value)[0]
        elif code == 3:
            opts["router"] = ips(value)
        elif code == 6:
            opts["dns"] = ips(value)
        elif code == 51:
            opts["lease"] = struct.unpack("!I", value)[0]
        elif code == 54:
            opts["server"] = ips(value)[0]
    return out
