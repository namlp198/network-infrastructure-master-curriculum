<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M04 — IP Addressing & Subnetting

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [4.1](lessons/4.1-number-systems.md) | Number systems | khung |
| [4.2](lessons/4.2-ipv4-addressing.md) | IPv4 addressing | khung |
| [4.3](lessons/4.3-subnetting.md) | Subnetting | khung |
| [4.4](lessons/4.4-ipv6.md) | IPv6 | khung |
| [4.5](lessons/4.5-nat.md) | NAT | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-04-01](labs/LAB-04-01.md) | Tính subnet bằng tay và kiểm tra bằng công cụ. | khung |
| [LAB-04-02](labs/LAB-04-02.md) | Thiết kế IP plan cho doanh nghiệp 500 thiết bị. | khung |
| [LAB-04-03](labs/LAB-04-03.md) | Thiết kế VLSM cho nhiều phòng ban. | khung |
| [LAB-04-04](labs/LAB-04-04.md) | Cấu hình DHCP scope theo từng VLAN bằng DHCP server tích hợp của router/firewall lab (DHCP server Linux và DHCP relay học ở M07). | khung |
| [LAB-04-05](labs/LAB-04-05.md) | Cấu hình NAT/PAT trên router hoặc firewall lab. | khung |
| [LAB-04-06](labs/LAB-04-06.md) | Dựng IPv6 dual-stack. | khung |
| [LAB-04-07](labs/LAB-04-07.md) | Kiểm tra IPv6 Neighbor Discovery. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế hệ thống địa chỉ IP có cấu trúc, không trùng lặp, dễ mở rộng và dễ vận hành.

### 4.1. Number systems

- Binary, decimal và hexadecimal.
- Bit, byte, octet.
- Chuyển đổi địa chỉ IPv4 giữa decimal và binary.
- Bitwise AND và subnet mask.

### 4.2. IPv4 addressing

- IPv4 address structure.
- Network ID và host ID.
- Subnet mask.
- Network address và broadcast address.
- Usable host range.
- Private address ranges.
- Public IP.
- Loopback và link-local.
- APIPA.
- CIDR notation.

### 4.3. Subnetting

- Fixed-length subnet mask.
- VLSM.
- Supernetting và route summarization.
- Subnet planning.
- Address allocation.
- Point-to-point subnet.
- Subnet dành cho infrastructure, server, client, IoT và guest.

### 4.4. IPv6

- IPv6 address format.
- Global unicast.
- Link-local.
- Unique local.
- Multicast và anycast.
- SLAAC.
- DHCPv6.
- Neighbor Discovery Protocol.
- Router Advertisement.
- IPv6 routing fundamentals.
- Dual stack và transition mechanisms.

### 4.5. NAT

- Static NAT.
- Dynamic NAT.
- PAT / NAT overload.
- Source NAT và destination NAT.
- Port forwarding.
- NAT limitations.
- NAT và end-to-end connectivity.

### Bài lab

1. Tính subnet bằng tay và kiểm tra bằng công cụ.
2. Thiết kế IP plan cho doanh nghiệp 500 thiết bị.
3. Thiết kế VLSM cho nhiều phòng ban.
4. Cấu hình DHCP scope theo từng VLAN bằng DHCP server tích hợp của router/firewall lab (DHCP server Linux và DHCP relay học ở M07).
5. Cấu hình NAT/PAT trên router hoặc firewall lab.
6. Dựng IPv6 dual-stack.
7. Kiểm tra IPv6 Neighbor Discovery.

### Tiêu chí hoàn thành

- Tính subnet chính xác.
- Thiết kế IP plan có quy tắc đặt tên và dự phòng mở rộng.
- Phân biệt được NAT, PAT và routing.
- Hiểu được cơ chế cơ bản của IPv6.
