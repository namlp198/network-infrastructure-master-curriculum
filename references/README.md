<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Tài liệu tham khảo

Link chưa được kiểm tra lại khi dựng repo.

## Chứng chỉ

Các chứng chỉ quốc tế dưới đây hữu ích để đối chiếu phạm vi kiến thức theo từng chặng (năng lực thực chiến qua Portfolio Lab và Capstone vẫn là thước đo chính):

- **CompTIA Network+ / Cisco CCNA:** đối chiếu giai đoạn Foundation & Engineering cơ bản (`M01–M05`).
- **Cisco CCNP Enterprise (ENCOR / ENARSI):** đối chiếu phần Routing nâng cao, Multicast, QoS và Enterprise/SD-WAN (`M05`, `M09`, `M10`).
- **CWNA (Certified Wireless Network Administrator — CWNP):** chứng chỉ Wi-Fi trung lập hãng xuất sắc; **đặc biệt khuyến nghị** cho kỹ sư theo **Robotics Track** (`M06`).
- **CompTIA Security+ / ISA-IEC 62443 Cybersecurity Fundamentals:** đối chiếu nền tảng bảo mật IT và bảo mật công nghiệp OT (`M08`, `M11.5`).
- **Linux Foundation LFCS / AWS hoặc GCP Networking Specialty:** tham chiếu mở rộng cho mảng Linux Networking (`M07`) và Cloud/Hybrid VPC (`M09.5`).

## Tiêu chuẩn và RFC

### 8.1. Chuẩn IEEE & IEC

- **IEEE 802.3:** Họ chuẩn Ethernet có dây (gồm `802.3af/at/bt` PoE và `802.3br` Interspersing Express Traffic cho TSN preemption).
- **IEEE 802.1Q (2018/2022):** Chuẩn hợp nhất hiện hành cho VLAN, Bridging, MSTP, `802.1p` PCP và các cơ chế TSN đã gộp vào (`802.1Qbv` Time-Aware Shaper, `802.1Qbu` Frame Preemption…).
- **IEEE 802.1D-2004:** Chuẩn bridging lịch sử đã gộp RSTP (`802.1w` gốc); mọi phát triển mới hiện nay đều nằm trong `802.1Q`.
- **IEEE 802.1AX:** Link Aggregation / LACP (tách ra từ `802.3ad` cũ) và **IEEE 802.1AB** (LLDP).
- **IEEE 802.1X:** Port-Based Network Access Control.
- **IEEE 802.11:** Họ chuẩn Wireless LAN (các bản sửa đổi `k`, `v`, `r`, `w` đã được gộp vào bản chuẩn hợp nhất `802.11-2020` trở đi; tiếp nối bởi `802.11ax` và `802.11be`).
- **IEEE 1588 (PTP)**, **IEEE 802.1AS (gPTP)** và **IEEE 802.1CB (FRER)**.
- **IEC 62439-2 (MRP)**, **IEC 62439-3 (PRP & HSR)** và bộ tiêu chuẩn an ninh mạng công nghiệp **ISA/IEC 62443**.

### 8.2. RFC trọng tâm theo từng Module

| Module | Các RFC chính nên đọc trực tiếp phần cơ chế |
|---|---|
| **M02** | `791` (IPv4), `8200` (IPv6), **`9293` (TCP hợp nhất mới)**, `768` (UDP), **`9000` (QUIC)**, `826` (ARP), `792` / `4443` (ICMP / ICMPv6), `8201` (PMTUD IPv6), `1034` / `1035` (DNS) |
| **M03** | `4541` (Khuyến nghị triển khai cho IGMP và MLD Snooping switches) |
| **M04** | `1918` (Private IPv4), `6598` (CGNAT `100.64/10`), `3021` (`/31` P2P), `4632` (CIDR), `4291` & `5952` (IPv6 Addressing & Text Rep), `4861` (NDP), `4862` (SLAAC), `8415` (DHCPv6), `8305` (Happy Eyeballs v2), `5737` / `3849` (Documentation Prefixes) |
| **M05** | `2328` (OSPFv2), `5340` (OSPFv3), `4271` (BGP-4), `5880` (BFD), **`9568` (VRRPv3)**, `2236` / `3376` (IGMPv2/v3), `3810` (MLDv2), `7761` (PIM-SM), `4607` (SSM), `2474` (DSCP), `3246` (EF), `2597` (AF), `4594` (QoS Service Classes), **`8290` (`fq_codel`)** |
| **M06** | **`8325` (Ánh xạ chuẩn DSCP ↔ IEEE 802.11 User Priority / WMM)** |
| **M07** | `2131` (DHCPv4), `5905` (NTPv4) |
| **M08** | **`4890` (Khuyến nghị lọc ICMPv6 trên Firewall)**, `5280` (X.509 PKI Certificate & CRL), `8446` (TLS 1.3), `8555` (ACME) |
| **M09** | `7348` (VXLAN), `7432` (BGP MPLS-Based Ethernet VPN / EVPN), `7938` (Sử dụng BGP trong Data Center quy mô lớn) |
| **M12** | `6241` (NETCONF), `7950` (YANG 1.1), `8040` (RESTCONF) |

> [!TIP]
> Khi tra cứu trên RFC Editor, luôn kiểm tra dòng trạng thái siêu dữ liệu ở góc trên cùng (**Obsoleted by** / **Updated by**) để không đọc nhầm bản đặc tả đã lỗi thời.

## Nguồn học

- RFC Editor: https://www.rfc-editor.org/
- Wireshark User's Guide & Sample Captures: https://www.wireshark.org/docs/
- Linux Kernel Networking Documentation: https://docs.kernel.org/networking/
- `nftables` Official Wiki: https://wiki.nftables.org/
- WireGuard Technical Whitepaper & Quickstart: https://www.wireguard.com/
- FRRouting User Guide: https://docs.frrouting.org/
- Containerlab Documentation: https://containerlab.dev/
- OPNsense Documentation: https://docs.opnsense.org/
- Cisco Networking Academy (NetAcad): https://www.netacad.com/
- CWNP (Wireless LAN Standards & Whitepapers): https://www.cwnp.com/
- NetBox Documentation: https://netboxlabs.com/docs/netbox/
- Ansible Network Automation Guide: https://docs.ansible.com/
- Batfish Network Validation: https://batfish.org/
- OpenConfig & `gnmic`: https://openconfig.net/ và https://gnmic.openconfig.net/
- Prometheus & Grafana Docs: https://prometheus.io/docs/ và https://grafana.com/docs/
- `linuxptp` Project: https://linuxptp.nwtime.org/
- ISA/IEC 62443 Overview: https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards
- ROS 2 Official Documentation (Networking & DDS/Zenoh Guides): https://docs.ros.org/
- eProsima Fast DDS Docs: https://fast-dds.docs.eprosima.com/
- Eclipse Cyclone DDS Docs: https://cyclonedds.io/docs/
- ROS 2 `rmw_zenoh`: https://github.com/ros2/rmw_zenoh
