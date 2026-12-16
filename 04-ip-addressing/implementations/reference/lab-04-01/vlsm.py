"""LAB-04-01 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress


def allocate(base: str, needs: list) -> dict:
    block = ipaddress.ip_network(base)
    cursor, end, out = int(block.network_address), int(block.broadcast_address) + 1, {}
    # xếp giảm dần nên con trỏ luôn nằm đúng biên của khối kế tiếp
    for name, hosts in sorted(needs, key=lambda n: -n[1]):
        bits = max(2, (hosts + 1).bit_length())
        if cursor + (1 << bits) > end:
            raise ValueError(f"không đủ chỗ cho {name}")
        out[name] = f"{ipaddress.IPv4Address(cursor)}/{32 - bits}"
        cursor += 1 << bits
    return out


def summary(prefixes: list) -> str:
    nets = [ipaddress.ip_network(p) for p in prefixes]
    out = nets[0]
    while not all(n.subnet_of(out) for n in nets):
        out = out.supernet()
    return str(out)


def extra_addresses(prefixes: list) -> int:
    return ipaddress.ip_network(summary(prefixes)).num_addresses - sum(
        ipaddress.ip_network(p).num_addresses for p in prefixes)
