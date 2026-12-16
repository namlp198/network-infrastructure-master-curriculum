"""LAB-03-07 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress
import socket
import struct


def group_mac(group: str) -> str:
    low = int(ipaddress.IPv4Address(group)) & 0x7FFFFF
    return ":".join(f"{x:02x}" for x in bytes.fromhex("01005e") + low.to_bytes(3, "big"))


def parse_igmp(packet: bytes) -> list:
    if len(packet) < 20 or packet[9] != 2:
        return []
    body = packet[(packet[0] & 0xF) * 4:]
    if len(body) < 8:
        return []
    type_ = body[0]
    if type_ in (0x11, 0x16, 0x17):
        return [({0x11: "query", 0x16: "report", 0x17: "leave"}[type_], socket.inet_ntoa(body[4:8]))]
    if type_ != 0x22:
        return []
    out, pos = [], 8
    for _ in range(struct.unpack("!H", body[6:8])[0]):
        kind, aux, nsrc = struct.unpack_from("!BBH", body, pos)
        group = socket.inet_ntoa(body[pos + 4:pos + 8])
        out.append(("leave" if kind in (1, 3) and nsrc == 0 else "report", group))
        pos += 8 + 4 * nsrc + 4 * aux
    return out


class Snooper:
    def __init__(self, ports, timeout: float = 260):
        self.ports, self.timeout = set(ports), timeout
        self.members, self.mrouters = {}, {}

    def receive(self, port, kind, group, t):
        if kind == "query":
            self.mrouters[port] = t + self.timeout
        elif kind == "report":
            self.members[group, port] = t + self.timeout
        else:
            self.members.pop((group, port), None)

    def out_ports(self, group, in_port, t) -> set:
        if ipaddress.IPv4Address(group) in ipaddress.IPv4Network("224.0.0.0/24"):
            return self.ports - {in_port}
        out = {p for (g, p), until in self.members.items() if g == group and until > t}
        out |= {p for p, until in self.mrouters.items() if until > t}
        return out - {in_port}
