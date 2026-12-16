"""LAB-04-05 — lời giải tham khảo. Chỉ xem sau khi tự làm."""


class Napt:
    def __init__(self, public_ip, first_port=61000, udp_timeout=30, tcp_timeout=3600):
        self.ip, self.next = public_ip, first_port
        self.timeout = {"udp": udp_timeout, "tcp": tcp_timeout}
        self.static = {}
        self.table = {}  # (proto, public_port) -> [private, peer, hết hạn]

    def forward(self, proto, public_port, private_ip, private_port):
        self.static[proto, public_port] = (private_ip, private_port)

    def _expire(self, t):
        self.table = {k: v for k, v in self.table.items() if v[2] > t}

    def outbound(self, proto, src, sport, dst, dport, t):
        self._expire(t)
        for (p, port), entry in self.table.items():
            if p == proto and entry[0] == (src, sport) and entry[1] == (dst, dport):
                entry[2] = t + self.timeout[proto]
                return self.ip, port
        port = sport
        while (proto, port) in self.table or (proto, port) in self.static:
            port, self.next = self.next, self.next + 1
        self.table[proto, port] = [(src, sport), (dst, dport), t + self.timeout[proto]]
        return self.ip, port

    def inbound(self, proto, src, sport, public_port, t):
        self._expire(t)
        entry = self.table.get((proto, public_port))
        if entry and entry[1] == (src, sport):
            entry[2] = t + self.timeout[proto]
            return entry[0]
        return self.static.get((proto, public_port))
