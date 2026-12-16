<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M04 — IP Addressing & Subnetting

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [4.1](lessons/4.1-number-systems-bitwise-logic.md) | Number systems & Bitwise logic | đã viết |
| [4.2](lessons/4.2-ipv4-addressing.md) | IPv4 addressing | đã viết |
| [4.3](lessons/4.3-subnetting-ip-planning.md) | Subnetting & IP Planning | đã viết |
| [4.4](lessons/4.4-ipv6-architecture.md) | IPv6 Architecture | đã viết |
| [4.5](lessons/4.5-network-address-translation-nat.md) | Network Address Translation (NAT) | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-04-01](labs/LAB-04-01.md) | Tính tay VLSM và route summary cho 5 bài toán chia mạng khác nhau, sau đó đối chiếu bằng công cụ CLI (`ipcalc` / Python `ipaddress`). | đã viết |
| [LAB-04-02](labs/LAB-04-02.md) | Thiết kế bảng quy hoạch IP Dual-Stack (IPv4 + IPv6 ULA/GUA) hoàn chỉnh cho doanh nghiệp 500 thiết bị gồm 6 vùng chức năng và 2 chi nhánh, đảm bảo mỗi chi nhánh gom được thành 1 prefix tổng hợp duy nhất. | đã viết |
| [LAB-04-03](labs/LAB-04-03.md) | Cấu hình cấp phát IPv4 theo từng VLAN bằng DHCP tích hợp sẵn trên router/firewall lab (triển khai DHCP server độc lập và DHCP Relay trên Linux sẽ học sâu ở `M07`). | đã viết |
| [LAB-04-04](labs/LAB-04-04.md) | Triển khai mạng Dual-Stack với IPv6 RA/SLAAC; bắt gói ICMPv6 để quan sát trọn vẹn quá trình DAD và nhận prefix từ bản tin RA. | đã viết |
| [LAB-04-05](labs/LAB-04-05.md) | Cấu hình SNAT (ra Internet giả lập) và DNAT (port forwarding vào web server nội bộ), kiểm tra bảng state/conntrack trên router/firewall. | đã viết |

## Đề cương (trích giáo trình)


### Mục tiêu

Nắm vững toán học nhị phân/thập lục phân của địa chỉ mạng và thiết kế quy hoạch địa chỉ Dual-Stack (IPv4 + IPv6) phân cấp, dễ gom tuyến (summarization), không xung đột và sẵn sàng mở rộng.

### 4.1. Number systems & Bitwise logic

- Hệ nhị phân (binary), thập phân (decimal), thập lục phân (hexadecimal) và chuyển đổi nhanh không phụ thuộc máy tính.
- Bit, nibble, byte/octet và ranh giới bit trong prefix mạng.
- Phép toán Bitwise AND/OR để xác định Network ID, Broadcast Address và kiểm tra hai IP có thuộc cùng subnet hay không.

### 4.2. IPv4 addressing

- Cấu trúc địa chỉ IPv4 32-bit, Subnet Mask và ký hiệu CIDR (`/0` đến `/32`).
- Network address, Directed broadcast address và dải host khả dụng.
- Các trường hợp đặc biệt: `/31` cho liên kết điểm-điểm (RFC 3021 — không tốn IP broadcast/network) và `/32` cho Loopback / Host route.
- Dải Private (RFC 1918), Shared Address Space CGNAT (`100.64.0.0/10` — RFC 6598, rất hay gặp trên mạng 4G/5G và ISP gia đình), Link-local/APIPA (`169.254.0.0/16`), Loopback (`127.0.0.0/8`) và dải Documentation (RFC 5737).

### 4.3. Subnetting & IP Planning

- Chia mạng con kích thước cố định (FLSM) và kích thước biến thiên (**VLSM**).
- Supernetting và **Route Summarization / Aggregation**: nguyên tắc cấp phát khối IP liên tục theo vị trí/vùng để bảng định tuyến gọn nhẹ.
- Phương pháp lập IP Plan thực tế: phân bổ không gian dự phòng (growth headroom), quy ước địa chỉ nhất quán cho gateway, switch/AP management, server, client, IoT/OT, P2P link và guest.

### 4.4. IPv6 Architecture

- Biểu diễn địa chỉ IPv6 128-bit và quy tắc rút gọn chuẩn (RFC 5952).
- Phân loại địa chỉ: Global Unicast (`2000::/3`), Unique Local — ULA (`fc00::/7`, thực tế dùng `fd00::/8` kèm Global ID ngẫu nhiên 40-bit), Link-Local (`fe80::/10`), Multicast (`ff00::/8`, đặc biệt solicited-node multicast) và Anycast.
- Quy hoạch prefix IPv6 chuẩn: vì sao subnet LAN tiêu chuẩn luôn là `/64`; phân bổ khối `/48` cho site và `/56` cho chi nhánh nhỏ.
- **Neighbor Discovery Protocol (NDP — RFC 4861)**: Router Solicitation (RS), Router Advertisement (RA — các cờ `A`, `M`, `O`), Neighbor Solicitation/Advertisement và Duplicate Address Detection (DAD).
- Cấp phát địa chỉ tự động: **SLAAC (RFC 4862)**, Privacy Extensions, Stable Privacy Addresses (RFC 7217) vs **Stateful/Stateless DHCPv6 (RFC 8415)** và RDNSS.
- Kiến trúc Dual-Stack, thuật toán Happy Eyeballs (RFC 8305) và tổng quan cơ chế chuyển đổi (NAT64/DNS64).

### 4.5. Network Address Translation (NAT)

- Phân loại: Static NAT (1:1), Dynamic NAT, **PAT / NAT Overload (NAPT)**.
- Phân biệt theo chiều tác động: Source NAT (SNAT/Masquerade) và Destination NAT (DNAT / Port Forwarding); Hairpin NAT.
- Bảng trạng thái dịch địa chỉ, timeout của phiên UDP vs TCP trên bộ NAT.
- Hạn chế kiến trúc của NAT: phá vỡ mô hình kết nối đầu-cuối (end-to-end), cản trở kết nối chủ động từ ngoài vào (đặc biệt dưới CGNAT hai lớp), rắc rối với giao thức nhúng IP vào payload hoặc multicast.

### Bài lab

1. Tính tay VLSM và route summary cho 5 bài toán chia mạng khác nhau, sau đó đối chiếu bằng công cụ CLI (`ipcalc` / Python `ipaddress`).
2. Thiết kế bảng quy hoạch IP Dual-Stack (IPv4 + IPv6 ULA/GUA) hoàn chỉnh cho doanh nghiệp 500 thiết bị gồm 6 vùng chức năng và 2 chi nhánh, đảm bảo mỗi chi nhánh gom được thành 1 prefix tổng hợp duy nhất.
3. Cấu hình cấp phát IPv4 theo từng VLAN bằng DHCP tích hợp sẵn trên router/firewall lab (triển khai DHCP server độc lập và DHCP Relay trên Linux sẽ học sâu ở `M07`).
4. Triển khai mạng Dual-Stack với IPv6 RA/SLAAC; bắt gói ICMPv6 để quan sát trọn vẹn quá trình DAD và nhận prefix từ bản tin RA.
5. Cấu hình SNAT (ra Internet giả lập) và DNAT (port forwarding vào web server nội bộ), kiểm tra bảng state/conntrack trên router/firewall.

### Tiêu chí hoàn thành

- Tính subnet, VLSM và gộp prefix (summarization) nhanh, không sai sót biên địa chỉ.
- Lập được tài liệu IP Plan chuyên nghiệp có cấu trúc phân cấp, quy ước đặt số rõ ràng và dư địa mở rộng tối thiểu 30–50%.
- Hiểu rõ sự khác nhau giữa IPv4 ARP/DHCP và IPv6 NDP/SLAAC/DHCPv6.
- Giải thích được cơ chế bảng trạng thái PAT/SNAT/DNAT và nhận diện được tình huống thiết bị nằm sau CGNAT.
