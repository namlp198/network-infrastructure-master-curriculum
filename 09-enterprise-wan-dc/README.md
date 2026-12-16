<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M09 — Enterprise, WAN & Data Center

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [9.1](lessons/9.1-enterprise-architecture.md) | Enterprise architecture | khung |
| [9.2](lessons/9.2-wan.md) | WAN | khung |
| [9.3](lessons/9.3-data-center-networking.md) | Data Center networking | khung |
| [9.4](lessons/9.4-virtual-networking.md) | Virtual networking | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-09-01](labs/LAB-09-01.md) | Thiết kế mạng doanh nghiệp có nhiều VLAN. | khung |
| [LAB-09-02](labs/LAB-09-02.md) | Mô phỏng ba chi nhánh kết nối qua WAN. | khung |
| [LAB-09-03](labs/LAB-09-03.md) | Thiết lập hai đường Internet và failover. | khung |
| [LAB-09-04](labs/LAB-09-04.md) | Dựng lab spine-leaf cơ bản. | khung |
| [LAB-09-05](labs/LAB-09-05.md) | Thực hành Linux bridge và Open vSwitch. | khung |
| [LAB-09-06](labs/LAB-09-06.md) | Kiểm tra Docker network và port mapping. | khung |
| [LAB-09-07](labs/LAB-09-07.md) | Triển khai Kubernetes network lab nếu đủ tài nguyên. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế hạ tầng có nhiều tầng, nhiều site, khả năng mở rộng và dự phòng.

### 9.1. Enterprise architecture

- Access, Distribution và Core.
- Three-tier architecture.
- Collapsed core.
- Campus network.
- Core/distribution redundancy.
- First-hop redundancy.
- Network segmentation.
- Enterprise WLAN.
- Management network.
- High availability.
- Capacity planning.

### 9.2. WAN

- Leased line.
- MPLS.
- Internet VPN.
- IPsec site-to-site.
- SD-WAN.
- Multi-WAN.
- Internet failover.
- WAN QoS.
- WAN routing.
- Provider handoff.
- SLA và service monitoring.

### 9.3. Data Center networking

> **[Core]:** spine-leaf, east-west/north-south, ECMP, lý do chuyển từ L2 sang L3 fabric. **[Elective]:** VXLAN, EVPN, BGP underlay chi tiết.

- Data center topology.
- Spine-leaf architecture.
- East-west và north-south traffic.
- Layer 2/Layer 3 fabric.
- VXLAN.
- EVPN.
- BGP underlay.
- Overlay network.
- ECMP.
- Data center redundancy.
- Load balancing.
- Network virtualization.

### 9.4. Virtual networking

> **[Core]:** Linux bridge, Open vSwitch, Docker networking. **[Elective]:** Kubernetes, CNI, network policy.

- Hypervisor virtual switch.
- VMware vSwitch concepts.
- Linux bridge.
- Open vSwitch.
- Docker bridge/host/overlay networking.
- Kubernetes networking.
- CNI concepts.
- Service networking.
- Network policy.
- Container network troubleshooting.

### Bài lab

1. Thiết kế mạng doanh nghiệp có nhiều VLAN.
2. Mô phỏng ba chi nhánh kết nối qua WAN.
3. Thiết lập hai đường Internet và failover.
4. Dựng lab spine-leaf cơ bản.
5. Thực hành Linux bridge và Open vSwitch.
6. Kiểm tra Docker network và port mapping.
7. Triển khai Kubernetes network lab nếu đủ tài nguyên.

### Tiêu chí hoàn thành

- Thiết kế được enterprise topology có dự phòng.
- Phân tích được trade-off giữa L2 extension và L3 routing.
- Hiểu mục tiêu của spine-leaf, VXLAN và EVPN.
- Chẩn đoán được lỗi kết nối trong môi trường ảo hóa/container.
