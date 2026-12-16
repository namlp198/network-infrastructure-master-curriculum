# Network Infrastructure Master Curriculum (tiếng Việt)

Giáo trình 40 tuần (36 tuần học + 4 tuần capstone) về Network Engineering, hạ tầng doanh nghiệp, mạng công nghiệp và mạng cho robot tự hành.

- Phiên bản giáo trình: **1.2** · Lab: Linux/WSL2, Python ≥ 3.10
- Tài liệu gốc đầy đủ: [CURRICULUM.md](CURRICULUM.md) · Lộ trình: [LEARNING-ROADMAP.md](LEARNING-ROADMAP.md) · [Nhật ký thay đổi](CHANGELOG.md)

## Bắt đầu

1. Đọc `CURRICULUM.md` mục 1–3 và chọn track (Enterprise hoặc Robotics).
2. Dựng môi trường: xem [env/README.md](env/README.md).
3. Vào [00-lab-tooling/](00-lab-tooling/README.md), học bài 0.1 → 0.4 và làm LAB-00-01 → 00-05.
4. Hồ sơ hai cấp: mỗi lab ghi gọn (`python tools/new_lab_record.py LAB-XX-YY`), cuối mỗi module đóng một bộ 8 thành phần (`python tools/new_lab_record.py MXX`).

## Module

| Module | Thư mục |
|---|---|
| M00 Lab Setup & Core Tooling | [00-lab-tooling](00-lab-tooling/README.md) |
| M01 Networking Fundamentals | [01-network-fundamentals](01-network-fundamentals/README.md) |
| M02 OSI & TCP/IP | [02-osi-tcpip](02-osi-tcpip/README.md) |
| M03 Ethernet, Switching & VLAN | [03-switching-vlan](03-switching-vlan/README.md) |
| M04 IP Addressing & Subnetting | [04-ip-addressing](04-ip-addressing/README.md) |
| M05 Routing, Multicast & QoS | [05-routing-multicast-qos](05-routing-multicast-qos/README.md) |
| M06 Wi-Fi | [06-wireless](06-wireless/README.md) |
| M07 Network Services & Linux | [07-services-linux](07-services-linux/README.md) |
| M08 Security, PKI & Firewall | [08-security-firewall](08-security-firewall/README.md) |
| M09 Enterprise, WAN, Cloud & DC | [09-enterprise-wan-dc](09-enterprise-wan-dc/README.md) |
| M10 Monitoring & Troubleshooting | [10-monitoring-troubleshooting](10-monitoring-troubleshooting/README.md) |
| M11 Industrial Networking & IoT | [11-industrial-iot](11-industrial-iot/README.md) |
| M12 Network Automation & NetDevOps | [12-automation-sdn](12-automation-sdn/README.md) |
| M13 Robotics Networking | [13-robotics-networking](13-robotics-networking/README.md) |

Capstone: [capstone/](capstone/). Khác: `env/` (môi trường), `tools/` (script), `templates/` (mẫu), `practice/` và `portfolio/` (hồ sơ lab của bạn), `references/`, `reports/`.

## Trạng thái nội dung

Repo có **14 module, 68 bài học, 81 lab, 5 đề capstone**. Đã viết đầy đủ: **M00** (bài 0.1–0.4, LAB-00-01…05), **M01** (bài 1.1–1.4, LAB-01-01…05), **M02** (bài 2.1–2.6, LAB-02-01…06), **M03** (bài 3.1–3.5, LAB-03-01…08), **M04** (bài 4.1–4.5, LAB-04-01…05) và **M05** (bài 5.1–5.5, LAB-05-01…08), kèm mã nền, test, lời giải tham khảo. Các module M06–M13 mới là khung sinh từ giáo trình (`Trạng thái: khung`).

Đã kiểm chứng: `python tools/check_labs.py` đạt trên Windows; topology lời giải của LAB-00-01 chạy và đạt `check_topology.py` trên WSL2. **Chưa chạy thử:** `bootstrap.sh`, `setup-wsl2.ps1`, các lệnh `tcpdump`/`tshark`/`iperf3` trong lab (máy dựng repo chưa cài các công cụ này); dữ liệu test iperf3 là JSON viết tay. Thí nghiệm tắt/bật TSO/GRO của LAB-00-03 đã kiểm trên WSL2 bằng socket Python (frame lớn nhất 65226 byte khi bật, 1514 byte khi tắt), chưa chạy bằng `iperf3`/`tcpdump`. M01: các bước netem, ping và UDP của LAB-01-02/04 đã chạy trên WSL2; LAB-01-03 kiểm bằng socket Python; phần phần cứng thật (LAB-01-01, 01-05) chưa chạy. M02: các luồng ARP/NDP, TCP, socket, TLS, PMTU và truy vấn DNS đã chạy trên WSL2 (capture bằng socket Python thay cho `tcpdump`); phần PMTU black hole, HTTP/3, `dig` và `tracepath` chưa chạy. M03: VLAN, trunk, inter-VLAN, STP, LACP, IGMP snooping/querier và PCP đã chạy trên WSL2; OVS RSTP, BPDU/root guard, LLDP, `iperf2`/`iperf3` và storm chưa chạy. M04: RA/SLAAC/DAD đã chạy trên WSL2; DHCP (`dnsmasq`), `radvd` và NAT (`nftables`) chưa chạy. M05: route tĩnh, floating route, ECMP và so sánh hàng đợi QoS đã chạy trên WSL2; FRR (OSPF, BFD, BGP, PIM), VRRP và `nftables` chưa chạy.

## Quy ước

- `CURRICULUM.md` là nguồn chuẩn. Sửa ở đó rồi chạy `python tools/build_repo.py .`; README module, capstone, `LEARNING-ROADMAP.md` và `references/README.md` được sinh lại, khung thừa bị xóa, bài học/lab đã viết tay được giữ nguyên.
- Lab chỉ chạy trong môi trường cô lập; không quét hoặc bắt gói trên mạng không có quyền.
- Tên tệp: chữ thường, không dấu, nối bằng gạch ngang.
