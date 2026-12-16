<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M05 — Routing, Multicast & QoS

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [5.1](lessons/5.1-routing-fundamentals.md) | Routing fundamentals | đã viết |
| [5.2](lessons/5.2-dynamic-routing-igp.md) | Dynamic routing — IGP | đã viết |
| [5.3](lessons/5.3-bgp-ecmp-tunneling.md) | BGP, ECMP & Tunneling | đã viết |
| [5.4](lessons/5.4-ip-multicast-routing.md) | IP Multicast Routing | đã viết |
| [5.5](lessons/5.5-qos-engineering.md) | QoS Engineering | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-05-01](labs/LAB-05-01.md) | Cấu hình định tuyến tĩnh Dual-Stack (IPv4 + IPv6) và dự phòng gateway bằng VRRPv3 trên lab 3 router (FRRouting trên Containerlab). | đã viết |
| [LAB-05-02](labs/LAB-05-02.md) | Triển khai OSPFv2 và OSPFv3 (single-area rồi mở rộng sang multi-area); chuyển link nối router sang `point-to-point` để loại bỏ bầu chọn DR/BDR không cần thiết. | đã viết |
| [LAB-05-03](labs/LAB-05-03.md) | Đo thời gian gián đoạn lưu lượng UDP 100 pkt/s khi đánh sập một đường truyền OSPF: so sánh trước và sau khi bật **BFD**. | đã viết |
| [LAB-05-04](labs/LAB-05-04.md) | Dựng phiên eBGP Dual-Stack giữa hai AS độc lập, quảng bá prefix tổng hợp; **[Elective]** viết route-map và prefix-list lọc tuyến đầu vào/đầu ra. | đã viết |
| [LAB-05-05](labs/LAB-05-05.md) | Cấu hình **PIM-SM** trên FRRouting (`pimd`) xuyên qua 2 router; phát luồng UDP multicast từ Subnet A sang Subnet B và kiểm tra bảng `(S,G)` / `(*,G)` cùng trạng thái RPF. | đã viết |
| [LAB-05-06](labs/LAB-05-06.md) | Cố tình tạo tuyến unicast bất đối xứng để làm hỏng RPF check; chẩn đoán lỗi bằng bộ đếm RPF failure và sửa lại kiến trúc định tuyến. | đã viết |
| [LAB-05-07](labs/LAB-05-07.md) | Đánh dấu DSCP (`EF` cho luồng điều khiển UDP gói nhỏ, `AF21` cho telemetry, `CS0` cho tải nền) bằng `nftables` và xác minh trong Wireshark. | đã viết |
| [LAB-05-08](labs/LAB-05-08.md) | Bóp băng thông liên kết xuống `10 Mbit/s` bằng `tc`, bơm tải nghẽn TCP đa luồng đồng thời với luồng điều khiển UDP: đo và lập biểu đồ so sánh RTT/jitter/loss giữa `pfifo`, hàng đợi phân lớp ưu tiên (`htb` + prio) và **`fq_codel` / `cake`**. | đã viết |

## Đề cương (trích giáo trình)


### Mục tiêu

Hiểu sâu cơ chế chuyển tiếp gói tin ở tầng 3, triển khai định tuyến tĩnh/động với khả năng hội tụ nhanh cho cả IPv4 và IPv6, định tuyến lưu lượng multicast xuyên subnet và thiết kế QoS kiểm soát độ trễ khi nghẽn mạng.

> [!IMPORTANT]
> Trong `v1.2`, module này được phân bổ **5 tuần trọn vẹn** (Tuần 9–13), trong đó **IP Multicast** (Tuần 12) và **QoS Engineering** (Tuần 13) mỗi mảng có 1 tuần độc lập để học viên đủ thời gian dựng lab và đo kiểm.

### 5.1. Routing fundamentals (Tuần 9)

- Tách biệt **Control Plane** (xây dựng RIB / Routing Table) và **Data Plane / Forwarding Plane** (tra cứu FIB + bảng adjacency để đóng gói lại frame L2 và giảm TTL/Hop Limit).
- Quy tắc bất biến khi tra cứu chuyển tiếp: **Longest Prefix Match (LPM)** luôn thắng Administrative Distance và Metric.
- Connected route, Static route, Default route (`0.0.0.0/0` và `::/0`), Floating static route và Null/Blackhole route (chống routing loop khi gom tuyến).
- Administrative Distance / Route Preference, Metric và tra cứu next-hop đệ quy (recursive lookup).
- Dự phòng gateway đầu tiên (FHRP): **VRRPv3 (RFC 9568 — hỗ trợ cả IPv4 và IPv6)**, khái niệm HSRP/GLBP, cơ chế preempt và theo dõi đường uplink (object/interface tracking).

### 5.2. Dynamic routing — IGP (Tuần 10)

- Phân loại giao thức định tuyến: Distance Vector (RIP — chỉ xét góc độ lịch sử) vs Link-State (**OSPF**, **IS-IS**) và tổng quan EIGRP.
- Kiến trúc **OSPFv2 (IPv4)** và **OSPFv3 (IPv6)**: LSDB, thuật toán Dijkstra (SPF), Router ID và phân cấp vùng (Area 0 backbone, multi-area).
- Máy trạng thái láng giềng OSPF (`Down` → `Init` → `2-Way` → `ExStart` → `Exchange` → `Loading` → `Full`) và các điều kiện bắt buộc để lên adjacency (timers, MTU, area, network type, authentication).
- Vai trò của DR/BDR trên mạng broadcast vs cấu hình `point-to-point` trên liên kết nối trực tiếp giữa hai router để tăng tốc hội tụ.
- Cách tính OSPF Cost (reference bandwidth cần chỉnh lại cho link 10G/100G), Passive Interface và rủi ro loop/suboptimal routing khi thực hiện Route Redistribution.
- **BFD (Bidirectional Forwarding Detection — RFC 5880)**: rút ngắn thời gian phát hiện đứt đường logic từ hàng chục giây xuống dưới 300 ms cho OSPF/BGP/Static/VRRP.

### 5.3. BGP, ECMP & Tunneling (Tuần 11)

**[Core]** — Kiến trúc nền tảng và 1 bài lab eBGP thực hành:

- Khái niệm Autonomous System (ASN 2-byte/4-byte), sự khác biệt giữa IGP và EGP.
- Phân biệt eBGP và iBGP; thiết lập phiên BGP peering qua TCP/179, quảng bá prefix và kiến trúc định tuyến của Internet.
- Cân bằng tải đa đường chi phí bằng nhau (**ECMP**), Policy-Based Routing (PBR) và nguyên lý đóng gói đường hầm (GRE tunnel, IPsec tunnel overview cùng tác động giảm MTU).

**[Elective]** — Chuyên sâu cho WAN & Data Center:

- Quy trình chọn đường đầy đủ của BGP (Weight/Local_Pref, AS_PATH, MED, eBGP > iBGP, IGP cost…).
- Kiểm soát chính sách định tuyến bằng Prefix-List, AS-Path Filter, Community và Route-Map.
- Bảo mật định tuyến Internet: chống rò rỉ tuyến (route leak), prefix filtering và xác thực nguồn gốc bằng **RPKI**.
- Thiết kế eBGP làm underlay cho Data Center Spine-Leaf (liên kết sang `M09.3`).

### 5.4. IP Multicast Routing (Tuần 12)

- Quy hoạch không gian địa chỉ Multicast: IPv4 `224.0.0.0/4` (link-local `224.0.0.0/24` không được router chuyển tiếp, administratively scoped `239.0.0.0/8`); IPv6 `ff00::/8` và ý nghĩa của trường Scope.
- Vai trò của TTL / Hop Limit trong việc khoanh vùng bán kính lan truyền gói multicast.
- Giao thức đăng ký nhóm tại mạng con: **IGMPv2 (RFC 2236)**, **IGMPv3 (RFC 3376)** và **MLDv2 (RFC 3810)**.
- Hai mô hình dịch vụ: **Any-Source Multicast (ASM)** và **Source-Specific Multicast (SSM — RFC 4607, đơn giản hơn vì không cần RP)**.
- Định tuyến multicast với **PIM-SM (RFC 7761)**: vai trò Rendezvous Point (RP), cây chia sẻ `(*,G)` (RPT) và quá trình chuyển sang cây đường đi ngắn nhất `(S,G)` (SPT switchover).
- Cơ chế chống lặp sống còn **RPF (Reverse Path Forwarding) Check**: router tra bảng unicast về nguồn phát `S`; vì sao định tuyến bất đối xứng (asymmetric routing) làm gói multicast bị drop âm thầm.
- Rào cản thực tế: vì sao multicast mặc định không đi qua được NAT, stateful firewall chưa mở rule, Wi-Fi công cộng hoặc hầu hết VPN L3; các giải pháp kiến trúc thay thế (chuyển sang unicast, GRE/VXLAN bọc dưới IPsec/WireGuard, multicast proxy/relay, hoặc dùng Discovery Server / Zenoh Router).
- Liên hệ ứng dụng thực tế: mDNS (`224.0.0.251` — link-local), SSDP, IPTV/camera streaming và ROS 2 DDS RTPS discovery (`239.255.0.1`).

### 5.5. QoS Engineering (Tuần 13)

- Định luật cốt lõi: *QoS không sinh thêm băng thông; QoS chỉ quản trị độ trễ, jitter và quyết định gói nào được đi trước hoặc bị hủy khi xảy ra nghẽn.*
- Mô hình IntServ vs **DiffServ**; cấu trúc trường **DSCP 6-bit (RFC 2474)** và ECN 2-bit trong IPv4 ToS / IPv6 Traffic Class.
- Các Per-Hop Behaviors (PHB) chuẩn: **EF (RFC 3246)** cho luồng thời gian thực độ trễ cực thấp, **AFxy (RFC 2597)** với phân mức ưu tiên hủy gói, Class Selector (CS) và Best Effort (DF/CS0); tham chiếu khung phân lớp dịch vụ **RFC 4594**.
- Phân loại (Classification), Đánh dấu (Marking), **Trust Boundary** và Re-marking tại biên mạng.
- Cơ chế lập lịch hàng đợi (Queuing/Scheduling): FIFO, Weighted Fair Queuing (WFQ/DRR), **Low-Latency / Strict Priority Queue (LLQ)** và nguy cơ bỏ đói băng thông (starvation) nếu không giới hạn trần cho hàng đợi ưu tiên.
- Thuật toán Token Bucket: phân biệt rõ **Policing** (cắt/hủy hoặc hạ bậc ngay gói vượt ngưỡng → gây burst drop) và **Shaping** (đệm vào hàng đợi làm mượt tốc độ phát ra → tăng nhẹ trễ nhưng hạn chế mất gói).
- Tránh tắc nghẽn và chống **Bufferbloat**: Tail drop, RED/WRED, ECN và các bộ quản lý hàng đợi chủ động hiện đại (**AQM**: CoDel, **`fq_codel` — RFC 8290**, **`CAKE`**).
- Tính toàn vẹn QoS đầu-cuối (End-to-End): bảo toàn hoặc sao chép nhãn DSCP ra header ngoài của đường hầm VPN (ToS copying) và ánh xạ DSCP ↔ 802.1p PCP ↔ Wi-Fi WMM.

### Bài lab

1. Cấu hình định tuyến tĩnh Dual-Stack (IPv4 + IPv6) và dự phòng gateway bằng VRRPv3 trên lab 3 router (FRRouting trên Containerlab).
2. Triển khai OSPFv2 và OSPFv3 (single-area rồi mở rộng sang multi-area); chuyển link nối router sang `point-to-point` để loại bỏ bầu chọn DR/BDR không cần thiết.
3. Đo thời gian gián đoạn lưu lượng UDP 100 pkt/s khi đánh sập một đường truyền OSPF: so sánh trước và sau khi bật **BFD**.
4. Dựng phiên eBGP Dual-Stack giữa hai AS độc lập, quảng bá prefix tổng hợp; **[Elective]** viết route-map và prefix-list lọc tuyến đầu vào/đầu ra.
5. Cấu hình **PIM-SM** trên FRRouting (`pimd`) xuyên qua 2 router; phát luồng UDP multicast từ Subnet A sang Subnet B và kiểm tra bảng `(S,G)` / `(*,G)` cùng trạng thái RPF.
6. Cố tình tạo tuyến unicast bất đối xứng để làm hỏng RPF check; chẩn đoán lỗi bằng bộ đếm RPF failure và sửa lại kiến trúc định tuyến.
7. Đánh dấu DSCP (`EF` cho luồng điều khiển UDP gói nhỏ, `AF21` cho telemetry, `CS0` cho tải nền) bằng `nftables` và xác minh trong Wireshark.
8. Bóp băng thông liên kết xuống `10 Mbit/s` bằng `tc`, bơm tải nghẽn TCP đa luồng đồng thời với luồng điều khiển UDP: đo và lập biểu đồ so sánh RTT/jitter/loss giữa `pfifo`, hàng đợi phân lớp ưu tiên (`htb` + prio) và **`fq_codel` / `cake`**.

### Tiêu chí hoàn thành

- Đọc bảng định tuyến, giải thích chính xác đường đi theo LPM và chẩn đoán nhanh lỗi thiếu tuyến chiều về (return route).
- Triển khai thành thạo OSPFv2/OSPFv3 kèm BFD và giải thích được vai trò của VRRP cùng eBGP.
- Chứng minh bằng thực nghiệm cơ chế RPF trong PIM-SM và giải thích vì sao multicast cần giải pháp riêng khi qua NAT/VPN.
- Thiết kế được ma trận QoS (Traffic Class → DSCP → Queue/Policer) và chứng minh bằng số đo thực tế việc triệt tiêu bufferbloat cho luồng nhạy trễ dưới tải nghẽn 100%.
