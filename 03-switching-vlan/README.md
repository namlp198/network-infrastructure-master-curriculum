<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M03 — Ethernet, Switching & VLAN

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [3.1](lessons/3.1-ethernet-switching.md) | Ethernet switching | đã viết |
| [3.2](lessons/3.2-vlan-trunking.md) | VLAN & Trunking | đã viết |
| [3.3](lessons/3.3-loop-prevention-va-link-aggregation.md) | Loop prevention và Link Aggregation | đã viết |
| [3.4](lessons/3.4-discovery-va-bao-mat-tang-truy-cap-first-hop-secur.md) | Discovery và bảo mật tầng truy cập (First-Hop Security) | đã viết |
| [3.5](lessons/3.5-multicast-va-qos-o-layer-2.md) | Multicast và QoS ở Layer 2 | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-03-01](labs/LAB-03-01.md) | Thiết lập 3 VLAN trên switch managed (hoặc OVS/Linux bridge VLAN filtering + Containerlab), cấu hình access port và trunk port. | đã viết |
| [LAB-03-02](labs/LAB-03-02.md) | Bắt gói trên đường trunk bằng Wireshark (`vlan.id == ...`) để xác minh thẻ 802.1Q và trường PCP. | đã viết |
| [LAB-03-03](labs/LAB-03-03.md) | Dựng Inter-VLAN routing cơ bản (Router-on-a-Stick hoặc SVI) với IP plan mẫu để kiểm chứng kết nối liên VLAN. | đã viết |
| [LAB-03-04](labs/LAB-03-04.md) | Cắm vòng lặp vật lý/ảo giữa các switch trong lab cô lập; quan sát RSTP khóa cổng Alternate, thay đổi Root Bridge có chủ đích và đo thời gian hội tụ khi rút một cáp. | đã viết |
| [LAB-03-05](labs/LAB-03-05.md) | Cấu hình LACP (active-active) gộp 2 cổng trunk giữa hai switch và xác minh trạng thái neighbor qua LLDP. | đã viết |
| [LAB-03-06](labs/LAB-03-06.md) | Phát luồng UDP multicast bằng `iperf2` (`iperf -s -u -B 239.1.1.1` ở receiver, `iperf -c 239.1.1.1 -u -T 4 -b 5M` ở sender — lưu ý `iperf3` không hỗ trợ multicast); chứng minh hiện tượng flood trên cổng không đăng ký khi tắt IGMP snooping. | đã viết |
| [LAB-03-07](labs/LAB-03-07.md) | Bật IGMP snooping **kèm IGMP querier**, xác nhận lưu lượng multicast chỉ còn đi ra đúng cổng có receiver. | đã viết |
| [LAB-03-08](labs/LAB-03-08.md) | Gắn nhãn PCP trên Linux VLAN sub-interface (`ip link set ... type vlan egress-qos-map`) và xác nhận giá trị PCP trong frame bắt được. | đã viết |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế, cấu hình và bảo vệ mạng LAN nhiều switch, phân tách miền quảng bá bằng VLAN, chống vòng lặp lớp 2 và kiểm soát hiệu quả lưu lượng multicast cùng mức ưu tiên QoS tại tầng truy cập.

### 3.1. Ethernet switching

- Tổng quan chuẩn họ IEEE 802.3.
- Cơ chế tự học địa chỉ MAC (Source MAC learning) và lão hóa bảng MAC/CAM (aging timer).
- Quy tắc chuyển mạch: Forwarding, Filtering, và Flooding (broadcast, multicast chưa lọc, và **unknown unicast flooding** khi bảng MAC đầy hoặc hết hạn).
- Phân biệt Collision Domain và Broadcast Domain.
- Phương thức chuyển mạch: Store-and-Forward vs Cut-Through.
- Auto-negotiation (FLP) và hậu quả kinh điển khi một đầu ép cứng full-duplex còn đầu kia để auto (duplex mismatch).

### 3.2. VLAN & Trunking

- Khái niệm Virtual LAN và lợi ích phân tách logic trên cùng hạ tầng vật lý.
- Phân biệt Access port (untagged) và Trunk port (tagged).
- Cấu trúc thẻ **IEEE 802.1Q** (4 byte: TPID `0x8100`, PCP 3-bit, DEI 1-bit, VID 12-bit) và việc tính lại FCS.
- Native VLAN và nguyên tắc bảo mật đối với Native VLAN trên đường trunk.
- Quy hoạch VLAN theo chức năng: Data, Voice VLAN, Management VLAN, IoT/OT, Guest.
- Nguyên lý Inter-VLAN routing: Router-on-a-Stick (sub-interface) vs Layer 3 Switch (SVI) — ở bài lab này sử dụng IP/Gateway mẫu cho sẵn.

### 3.3. Loop prevention và Link Aggregation

- Nguyên nhân gây Switching Loop và hiện tượng sập mạng nhanh do Broadcast Storm + MAC table instability (thrashing).
- Tiến hóa của Spanning Tree: STP gốc (`802.1D`), **RSTP** (gốc `802.1w`, đã gộp vào `802.1D-2004`) và **MSTP** (gốc `802.1s`, nay nằm trong `802.1Q`).
- Bầu chọn Root Bridge (Bridge Priority + MAC), tính Root Path Cost, xác định Port Roles (Root, Designated, Alternate, Backup) và Port States (Discarding, Learning, Forwarding).
- Các tính năng bảo vệ biên STP: Edge Port / PortFast, **BPDU Guard**, **Root Guard**, **Loop Guard**.
- Gộp băng thông và dự phòng liên kết: Link Aggregation và giao thức **LACP (IEEE 802.1AX)**; thuật toán băm phân tải (load-balancing hash theo L2/L3/L4).
- Kiến trúc Multi-Chassis Link Aggregation (MLAG / vPC) ở góc độ thiết kế loại bỏ cổng bị khóa bởi STP.

### 3.4. Discovery và bảo mật tầng truy cập (First-Hop Security)

- Giao thức khám phá láng giềng: **LLDP (IEEE 802.1AB)** và Cisco CDP (rủi ro lộ thông tin nếu bật ra cổng người dùng).
- Port Security (giới hạn số lượng MAC, xử lý vi phạm) và Storm Control.
- Chuỗi bảo vệ chống giả mạo IPv4: **DHCP Snooping** (tạo bảng binding) → **Dynamic ARP Inspection (DAI)** → **IP Source Guard**.
- Bảo vệ tầng truy cập IPv6: **RA Guard** (chống máy trạm phát Router Advertisement giả) và **DHCPv6 Guard**.

### 3.5. Multicast và QoS ở Layer 2

- Ánh xạ địa chỉ Multicast IP sang MAC: IPv4 `01:00:5e:xx:xx:xx` (chỉ lấy 23 bit cuối của IP 28-bit → hiện tượng trùng 32 nhóm IPv4 vào chung 1 địa chỉ MAC) và IPv6 `33:33:xx:xx:xx:xx`.
- Hành vi mặc định của switch: flood toàn bộ frame multicast ra mọi cổng cùng VLAN chẳng khác gì broadcast.
- **IGMP Snooping (RFC 4541)** và **MLD Snooping**: nghe lén bản tin Report/Leave để chỉ mở cổng có người nhận.
- Vai trò bắt buộc của **IGMP Querier** và cổng **mrouter**: vì sao trên một VLAN thuần Layer 2 (không có router multicast), IGMP snooping sẽ ngừng chuyển tiếp sau vài phút nếu không bật IGMP Snooping Querier trên switch.
- Tác hại nghiêm trọng khi để multicast flood tràn sang cổng nối Access Point Wi-Fi.
- QoS Layer 2: trường **802.1p / PCP** (3 bit = 8 mức ưu tiên `0..7`), khái niệm **Trust Boundary** tại cổng switch, số lượng hàng đợi phần cứng trên cổng egress và ánh xạ PCP → Queue.

### Bài lab

1. Thiết lập 3 VLAN trên switch managed (hoặc OVS/Linux bridge VLAN filtering + Containerlab), cấu hình access port và trunk port.
2. Bắt gói trên đường trunk bằng Wireshark (`vlan.id == ...`) để xác minh thẻ 802.1Q và trường PCP.
3. Dựng Inter-VLAN routing cơ bản (Router-on-a-Stick hoặc SVI) với IP plan mẫu để kiểm chứng kết nối liên VLAN.
4. Cắm vòng lặp vật lý/ảo giữa các switch trong lab cô lập; quan sát RSTP khóa cổng Alternate, thay đổi Root Bridge có chủ đích và đo thời gian hội tụ khi rút một cáp.
5. Cấu hình LACP (active-active) gộp 2 cổng trunk giữa hai switch và xác minh trạng thái neighbor qua LLDP.
6. Phát luồng UDP multicast bằng `iperf2` (`iperf -s -u -B 239.1.1.1` ở receiver, `iperf -c 239.1.1.1 -u -T 4 -b 5M` ở sender — lưu ý `iperf3` không hỗ trợ multicast); chứng minh hiện tượng flood trên cổng không đăng ký khi tắt IGMP snooping.
7. Bật IGMP snooping **kèm IGMP querier**, xác nhận lưu lượng multicast chỉ còn đi ra đúng cổng có receiver.
8. Gắn nhãn PCP trên Linux VLAN sub-interface (`ip link set ... type vlan egress-qos-map`) và xác nhận giá trị PCP trong frame bắt được.

### Tiêu chí hoàn thành

- Thiết kế được sơ đồ VLAN và trunking chuẩn tắc, không để hở lỗ hổng Native VLAN.
- Giải thích rành mạch cách RSTP bầu chọn Root Bridge, chống loop và vai trò của BPDU Guard / Root Guard.
- Đọc bảng MAC, bảng IGMP snooping và truy vết chính xác đường đi của một frame qua hệ thống nhiều switch.
- Giải thích và chứng minh được trên lab vì sao IGMP snooping bắt buộc phải có Querier trong VLAN.
