# Tài liệu tham khảo

Trích từ CURRICULUM.md (mục 7–9). Link chưa được kiểm tra lại khi dựng repo.

## Chứng chỉ

Các chứng chỉ dưới đây có thể dùng làm khung tham chiếu, không bắt buộc phải thi tất cả:

- CompTIA Network+ — kiến thức nền tảng.
- Cisco CCNA — switching, routing và network fundamentals.
- Cisco CCNP Enterprise — enterprise networking nâng cao.
- CompTIA Security+ — nền tảng an ninh mạng.
- CWNA (CWNP) — Wi-Fi vendor-neutral; rất nên có với robotics track.
- Chứng chỉ chuyên ngành của nhà cung cấp thiết bị — tùy hệ thống thực tế.

## Tiêu chuẩn và RFC

### 8.1. IEEE

- IEEE 802.3 — Ethernet (gồm 802.3af/at/bt PoE, 802.3br interspersing express traffic).
- IEEE 802.1Q — VLAN, bridging, MSTP, và các tính năng TSN đã gộp vào (Qbv, Qbu…).
- IEEE 802.1D-2004 — Bridging, bao gồm RSTP (802.1w gốc). Tham khảo lịch sử; chuẩn hiện hành cho bridging là 802.1Q.
- IEEE 802.1AX — Link Aggregation (LACP, trước đây là 802.3ad).
- IEEE 802.1X — Port-based network access control.
- IEEE 802.11 — Wireless LAN (k, v, r đã gộp vào bản 802.11 hợp nhất).
- IEEE 802.1AS — Timing and synchronization (gPTP).
- IEEE 802.1CB — Frame replication and elimination.
- IEEE 1588 — Precision Time Protocol.
- IEC 62443 — Industrial automation and control systems security.
- IEC 62439-2 (MRP), IEC 62439-3 (PRP/HSR).

### 8.2. RFC chính theo module

| Module | RFC |
|---|---|
| M02 | 791 (IPv4), 8200 (IPv6), 9293 (TCP), 768 (UDP), 826 (ARP), 792 / 4443 (ICMP/ICMPv6), 8201 (PMTUD IPv6), 1034/1035 (DNS) |
| M03 | 4541 (IGMP/MLD snooping) |
| M04 | 1918 (private), 4632 (CIDR), 4291 (IPv6 addressing), 4861 (ND), 4862 (SLAAC), 8415 (DHCPv6), 5737 / 3849 (địa chỉ cho tài liệu) |
| M05 | 2328 (OSPFv2), 5340 (OSPFv3), 4271 (BGP-4), 5880 (BFD), 9568 (VRRPv3), 2236 / 3376 (IGMP), 3810 (MLDv2), 7761 (PIM-SM), 4607 (SSM), 2474 (DSCP), 3246 (EF), 2597 (AF), 4594 (service classes), 8290 (fq_codel) |
| M06 | 8325 (ánh xạ DSCP ↔ 802.11 UP) |
| M07 | 2131 (DHCP), 5905 (NTPv4) |
| M08 | 4890 (lọc ICMPv6 trên firewall) |

Tra cứu tại RFC Editor; luôn kiểm tra trạng thái "Obsoleted by / Updated by" trước khi trích dẫn.

## Nguồn học

- Cisco Networking Academy: https://skillsforall.com/
- Cisco CCNA: https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html
- Wireshark Documentation: https://www.wireshark.org/docs/
- RFC Editor: https://www.rfc-editor.org/
- Linux Kernel Networking: https://docs.kernel.org/networking/
- FRRouting Documentation: https://docs.frrouting.org/
- Ansible Documentation: https://docs.ansible.com/
- Prometheus Documentation: https://prometheus.io/docs/
- Grafana Documentation: https://grafana.com/docs/
- Zabbix Documentation: https://www.zabbix.com/documentation/
- Containerlab: https://containerlab.dev/
- GNS3: https://www.gns3.com/
- EVE-NG: https://www.eve-ng.net/
- ISA/IEC 62443: https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards
- NetBox: https://netboxlabs.com/docs/netbox/
- Batfish: https://batfish.org/
- linuxptp: https://linuxptp.nwtime.org/
- CWNP (CWNA): https://www.cwnp.com/
- ROS 2 Documentation: https://docs.ros.org/
- Fast DDS: https://fast-dds.docs.eprosima.com/
- Cyclone DDS: https://cyclonedds.io/docs/
- rmw_zenoh: https://github.com/ros2/rmw_zenoh
