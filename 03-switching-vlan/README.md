<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M03 — Ethernet, Switching & VLAN

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [3.1](lessons/3.1-ethernet-switching.md) | Ethernet switching | khung |
| [3.2](lessons/3.2-vlan.md) | VLAN | khung |
| [3.3](lessons/3.3-loop-prevention-va-redundancy.md) | Loop prevention và redundancy | khung |
| [3.4](lessons/3.4-discovery-va-access-control.md) | Discovery và access control | khung |
| [3.5](lessons/3.5-multicast-va-qos-o-layer-2.md) | Multicast và QoS ở Layer 2 | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-03-01](labs/LAB-03-01.md) | Tạo 3 VLAN trên switch managed hoặc môi trường mô phỏng. | khung |
| [LAB-03-02](labs/LAB-03-02.md) | Cấu hình access port và trunk port. | khung |
| [LAB-03-03](labs/LAB-03-03.md) | Kiểm tra VLAN tag bằng Wireshark. | khung |
| [LAB-03-04](labs/LAB-03-04.md) | Cấu hình inter-VLAN routing. | khung |
| [LAB-03-05](labs/LAB-03-05.md) | Tạo switching loop trong lab cô lập và quan sát STP. | khung |
| [LAB-03-06](labs/LAB-03-06.md) | Cấu hình LACP giữa hai switch nếu thiết bị hỗ trợ. | khung |
| [LAB-03-07](labs/LAB-03-07.md) | Kiểm tra LLDP neighbor. | khung |
| [LAB-03-08](labs/LAB-03-08.md) | Gửi multicast (ví dụ iperf2 `iperf -s -u -B 239.1.1.1` ở receiver, `iperf -c 239.1.1.1 -u -T 4` ở sender; iperf3 không hỗ trợ multicast) và quan sát flood trên mọi port khi tắt IGMP snooping. | khung |
| [LAB-03-09](labs/LAB-03-09.md) | Bật IGMP snooping + querier, kiểm tra multicast chỉ còn đến port có receiver. | khung |
| [LAB-03-10](labs/LAB-03-10.md) | Đánh dấu PCP trên Linux VLAN interface (`egress-qos-map`) và kiểm tra tag bằng Wireshark. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế và quản trị LAN có nhiều switch, nhiều VLAN và có dự phòng lớp 2.

### 3.1. Ethernet switching

- IEEE 802.3 overview.
- MAC address learning.
- MAC address table / CAM table.
- Frame forwarding và filtering.
- Unknown unicast flooding.
- Broadcast domain.
- Collision domain.
- Store-and-forward và cut-through switching.
- Auto-negotiation và speed/duplex mismatch.

### 3.2. VLAN

- VLAN concept.
- Access port.
- Trunk port.
- IEEE 802.1Q tag.
- Native VLAN.
- VLAN ID.
- Voice VLAN.
- Management VLAN.
- VLAN design và segmentation.
- Inter-VLAN routing.

### 3.3. Loop prevention và redundancy

- Switching loop.
- Broadcast storm.
- Spanning Tree Protocol (802.1D gốc).
- RSTP (802.1w, đã gộp vào 802.1D-2004) và MSTP (802.1s, nay nằm trong 802.1Q).
- Root bridge và path cost.
- Port roles và port states.
- BPDU Guard, Root Guard, Loop Guard.
- Link Aggregation.
- LACP – IEEE 802.1AX.
- Multi-chassis link aggregation ở mức kiến trúc.

### 3.4. Discovery và access control

- LLDP.
- CDP.
- Port security.
- DHCP snooping.
- Dynamic ARP Inspection.
- IP Source Guard.
- Storm control.
- RA Guard và DHCPv6 Guard cho IPv6.

### 3.5. Multicast và QoS ở Layer 2

- Multicast MAC: ánh xạ IPv4 `01:00:5e` và IPv6 `33:33`; vì sao 32 group IPv4 dùng chung một MAC.
- Switch mặc định flood multicast như broadcast.
- IGMP snooping (RFC 4541) và MLD snooping.
- IGMP querier: snooping không hoạt động ổn định nếu VLAN không có querier.
- Mrouter port.
- Hệ quả của multicast flood trên VLAN có AP Wi-Fi.
- 802.1p / PCP (3 bit trong 802.1Q tag) và trust boundary.
- Hàng đợi trên switch: số queue, ánh xạ PCP → queue.

### Bài lab

1. Tạo 3 VLAN trên switch managed hoặc môi trường mô phỏng.
2. Cấu hình access port và trunk port.
3. Kiểm tra VLAN tag bằng Wireshark.
4. Cấu hình inter-VLAN routing.
5. Tạo switching loop trong lab cô lập và quan sát STP.
6. Cấu hình LACP giữa hai switch nếu thiết bị hỗ trợ.
7. Kiểm tra LLDP neighbor.
8. Gửi multicast (ví dụ iperf2 `iperf -s -u -B 239.1.1.1` ở receiver, `iperf -c 239.1.1.1 -u -T 4` ở sender; iperf3 không hỗ trợ multicast) và quan sát flood trên mọi port khi tắt IGMP snooping.
9. Bật IGMP snooping + querier, kiểm tra multicast chỉ còn đến port có receiver.
10. Đánh dấu PCP trên Linux VLAN interface (`egress-qos-map`) và kiểm tra tag bằng Wireshark.

### Tiêu chí hoàn thành

- Thiết kế được VLAN plan hợp lý.
- Phân biệt access và trunk.
- Giải thích được STP ngăn loop như thế nào.
- Phân tích được MAC table và luồng frame qua switch.
- Giải thích được vì sao IGMP snooping cần querier.
