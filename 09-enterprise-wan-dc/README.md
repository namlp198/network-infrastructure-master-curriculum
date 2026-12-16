<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M09 — Enterprise, WAN, Cloud & Data Center

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [9.1](lessons/9.1-enterprise-campus-architecture.md) | Enterprise Campus Architecture | khung |
| [9.2](lessons/9.2-wan-sd-wan-architecture.md) | WAN & SD-WAN Architecture | khung |
| [9.3](lessons/9.3-data-center-networking.md) | Data Center Networking | khung |
| [9.4](lessons/9.4-virtual-container-networking.md) | Virtual & Container Networking | khung |
| [9.5](lessons/9.5-cloud-hybrid-networking.md) | Cloud & Hybrid Networking | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-09-01](labs/LAB-09-01.md) | Mô phỏng mạng doanh nghiệp gồm Trụ sở chính (Collapsed Core + 4 VLAN) và 2 Chi nhánh nối qua WAN (Containerlab + FRRouting + OPNsense). | khung |
| [LAB-09-02](labs/LAB-09-02.md) | Thiết lập **Multi-WAN Failover** tại Trụ sở chính với 2 đường uplink Internet giả lập; cấu hình health-check tự động chuyển lưu lượng khi đường chính bị suy hao mất gói 20% (không chỉ khi rớt link vật lý). | khung |
| [LAB-09-03](labs/LAB-09-03.md) | Dựng một **Cloud VPC** thực tế (trên tầng miễn phí của AWS/GCP hoặc mô phỏng tương đương) gồm Public Subnet (chứa WireGuard/IPsec Hub) và Private Subnet (chứa App/Telemetry Server), cấu hình Security Group chặt chẽ và nối đường hầm Hybrid VPN từ lab On-Prem lên Cloud kèm DNS phân giải chéo. | khung |
| [LAB-09-04](labs/LAB-09-04.md) | Dựng mô hình **2-Spine, 4-Leaf L3 Fabric** trên Containerlab chạy eBGP ECMP; kiểm chứng băng thông phân tải qua cả 2 Spine và thời gian phục hồi khi tắt 1 Spine. **[Elective]** Cấu hình thêm VXLAN + BGP EVPN nối thông L2 giữa hai Leaf. | khung |
| [LAB-09-05](labs/LAB-09-05.md) | Triển khai dịch vụ container qua Docker custom bridge và `macvlan`/`ipvlan`, truy vết chính xác chuỗi biến đổi gói tin từ card vật lý qua `veth`, Linux bridge và rule `nftables` DNAT vào bên trong network namespace của container. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế hạ tầng mạng quy mô lớn có kiến trúc phân tầng, kết nối đa chi nhánh (WAN/SD-WAN), tích hợp liền mạch với mạng đám mây (Cloud & Hybrid VPC) và làm chủ nền tảng mạng trung tâm dữ liệu cùng môi trường container/ảo hóa.

### 9.1. Enterprise Campus Architecture

- Mô hình phân cấp 3 tầng (**Access — Distribution — Core**) vs **Collapsed Core** cho doanh nghiệp vừa.
- Thiết kế dự phòng không điểm lỗi đơn (No Single Point of Failure): redundant links, FHRP/MLAG, nguồn kép và định tuyến hội tụ nhanh (Routed Access vs L2 Distribution).
- Tích hợp Enterprise WLAN, mạng Out-of-Band Management (console server, quản trị tách rời data plane) và lập kế hoạch dung lượng (Capacity Planning & Oversubscription ratio).

### 9.2. WAN & SD-WAN Architecture

- So sánh các phương thức kết nối diện rộng: Leased Line/Metro Ethernet, MPLS L3VPN, Internet IPsec/WireGuard VPN và Cellular 4G/5G backup.
- Thiết kế **Multi-WAN** tại biên doanh nghiệp: Active/Backup failover vs Active/Active load sharing, giám sát sức khỏe đường truyền (SLA probing theo latency/jitter/packet loss chứ không chỉ theo trạng thái cổng vật lý).
- Kiến trúc **SD-WAN**: tách control/orchestration khỏi thiết bị biên, tự động dựng overlay tunnels và chọn đường theo ứng dụng (Application-aware routing) + WAN QoS tại điểm nghẽn uplink.
- Tiếp nhận đường truyền từ nhà mạng (Provider Handoff, BGP peering vs Static + IP SLA/BFD) và giám sát cam kết SLA.

### 9.3. Data Center Networking

> [!NOTE]
> **[Core]:** Kiến trúc Spine-Leaf, luồng lưu lượng East-West vs North-South, ECMP và lý do chuyển dịch từ mạng L2 STP truyền thống sang L3 Clos Fabric. **[Elective]:** Cấu hình sâu BGP Underlay + VXLAN/EVPN Overlay.

- Sự thay đổi mẫu hình lưu lượng trong DC hiện đại: **East-West traffic** (giữa các server/microservice) chiếm đa số so với **North-South traffic**.
- Kiến trúc **Spine-Leaf (Clos Topology)**: độ trễ đồng đều và dự đoán được (luôn qua đúng 1 Spine giữa 2 Leaf bất kỳ), mở rộng ngang dễ dàng bằng **ECMP** mà không bị STP khóa mất nửa băng thông.
- Khái niệm Underlay Network (IP/BGP L3 routing) và Overlay Network (**VXLAN** đóng gói frame L2 trong UDP/4789 kèm **BGP EVPN** làm control plane phân phối MAC/IP thay cho flood-and-learn).
- Tích hợp Load Balancer (L4 Anycast/ECMP vs L7 Reverse Proxy) và dự phòng máy chủ đa cổng (multi-homing tới cặp Leaf).

### 9.4. Virtual & Container Networking

> [!NOTE]
> **[Core]:** Hypervisor vSwitch, Linux Bridge, Open vSwitch và Docker Networking. **[Elective]:** Kiến trúc mạng Kubernetes, CNI và NetworkPolicy.

- Mạng trong tầng ảo hóa máy chủ: Hypervisor vSwitch (Proxmox Linux Bridge/OVS, khái niệm VMware vSwitch/port group), trunking VLAN trực tiếp vào hypervisor và SR-IOV ở góc độ hiệu năng.
- **Open vSwitch (OVS)** và các chế độ mạng của **Docker / Podman** (`bridge` kèm `nftables`/`iptables` DNAT, `host`, `macvlan`/`ipvlan`, `overlay`).
- **[Elective] Kubernetes Networking**: mô hình mạng phẳng của K8s (mọi Pod có IP riêng giao tiếp không qua NAT), cơ chế CNI (Cilium eBPF / Calico), phân biệt `ClusterIP` / `NodePort` / `LoadBalancer` / `Ingress` / `Gateway API` và cô lập vi mô bằng `NetworkPolicy`.

### 9.5. Cloud & Hybrid Networking

> [!NOTE]
> **[Core]:** Kiến trúc VPC/VNet, routing, Security Group vs NACL và nối Hybrid VPN từ On-Prem / Robot về Cloud Hub. **[Elective]:** Transit Gateway / Cloud Router + BGP động và Private Interconnect.

- Thành phần cốt lõi của mạng trên Cloud (AWS VPC / GCP VPC / Azure VNet): khác biệt bản chất với LAN vật lý (không có broadcast/multicast L2 thuần trên VPC, ARP được giả lập bởi SDN của nhà cung cấp cloud).
- Quy hoạch CIDR cho Cloud không trùng lặp với On-Premises; Public Subnet vs Private Subnet, Route Table, **Internet Gateway (IGW)** và **NAT Gateway / Cloud NAT** (chi phí và giới hạn cổng SNAT).
- Hai lớp tường lửa gốc trên Cloud: so sánh **Security Group** (Stateful, gắn ở mức card mạng instance/workload) và **Network ACL** (Stateless, gắn ở mức subnet).
- **Hybrid Connectivity:** dựng Site-to-Site IPsec VPN hoặc đặt **WireGuard VPN Hub** trên một Cloud VM có IP tĩnh để kết nối các chi nhánh và đội robot/thiết bị IoT nằm sau CGNAT về trung tâm; xử lý MTU (`1380–1420`), MSS Clamping và chuyển tiếp DNS hai chiều (Hybrid Split-DNS).
- **[Elective]** Kết nối quy mô lớn: BGP động qua IPsec VPN (AWS Transit Gateway / GCP Cloud Router), kết nối kênh riêng (Direct Connect / Dedicated Interconnect) và truy cập dịch vụ nội bộ qua Private Endpoint / PrivateLink.

### Bài lab

1. Mô phỏng mạng doanh nghiệp gồm Trụ sở chính (Collapsed Core + 4 VLAN) và 2 Chi nhánh nối qua WAN (Containerlab + FRRouting + OPNsense).
2. Thiết lập **Multi-WAN Failover** tại Trụ sở chính với 2 đường uplink Internet giả lập; cấu hình health-check tự động chuyển lưu lượng khi đường chính bị suy hao mất gói 20% (không chỉ khi rớt link vật lý).
3. Dựng một **Cloud VPC** thực tế (trên tầng miễn phí của AWS/GCP hoặc mô phỏng tương đương) gồm Public Subnet (chứa WireGuard/IPsec Hub) và Private Subnet (chứa App/Telemetry Server), cấu hình Security Group chặt chẽ và nối đường hầm Hybrid VPN từ lab On-Prem lên Cloud kèm DNS phân giải chéo.
4. Dựng mô hình **2-Spine, 4-Leaf L3 Fabric** trên Containerlab chạy eBGP ECMP; kiểm chứng băng thông phân tải qua cả 2 Spine và thời gian phục hồi khi tắt 1 Spine. **[Elective]** Cấu hình thêm VXLAN + BGP EVPN nối thông L2 giữa hai Leaf.
5. Triển khai dịch vụ container qua Docker custom bridge và `macvlan`/`ipvlan`, truy vết chính xác chuỗi biến đổi gói tin từ card vật lý qua `veth`, Linux bridge và rule `nftables` DNAT vào bên trong network namespace của container.

### Tiêu chí hoàn thành

- Thiết kế được kiến trúc mạng doanh nghiệp đa chi nhánh có dự phòng đường truyền và tránh được điểm lỗi đơn.
- Giải thích rõ ràng lý do các trung tâm dữ liệu hiện đại chọn L3 Spine-Leaf + ECMP thay cho L2 Spanning Tree mở rộng.
- Quy hoạch và kết nối thành công một Cloud VPC với mạng lab nội bộ qua VPN mà không bị xung đột IP, lỗi MTU hay lộ cổng dịch vụ private ra Internet.
- Truy vết và xử lý được lỗi kết nối mạng xuyên qua các lớp ảo hóa VM, Linux bridge/OVS và container namespace.
