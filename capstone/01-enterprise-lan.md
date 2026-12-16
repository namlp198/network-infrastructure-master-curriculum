<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Project 01 — Enterprise Campus & Hybrid Cloud Network

### Bài toán
Thiết kế và triển khai hạ tầng mạng Dual-Stack có dự phòng cho một doanh nghiệp gồm trụ sở chính nhiều phòng ban, Wi-Fi nội bộ/khách, cụm máy chủ tại chỗ và một VPC mở rộng trên Cloud.

### Yêu cầu kỹ thuật
- Phân tách VLAN theo chức năng (Users, Voice/Video, Servers, Guest, Out-of-Band Management).
- Định tuyến nội bộ dự phòng (OSPFv2/v3 + BFD + VRRPv3) và Multi-WAN failover ra Internet.
- Dịch vụ hạ tầng trên Linux: DHCP (+ Relay), Split-Horizon DNS, NTP (`chrony`).
- Kết nối Hybrid VPN (WireGuard/IPsec) lên một Cloud VPC có phân tách Public/Private Subnet và MSS Clamping chuẩn.
- Chính sách tường lửa phân vùng, cô lập mạng khách và giám sát tập trung bằng Prometheus/Grafana.
- Sinh cấu hình router/switch cốt lõi tự động từ Inventory/NetBox bằng Ansible + Jinja2.

### Deliverables
- Sơ đồ kiến trúc vật lý & logic (On-Prem + Cloud VPC) và tài liệu quy hoạch VLAN/IP Dual-Stack.
- Ma trận luật tường lửa (Firewall Rule Matrix) và bộ mã nguồn cấu hình/Ansible trong Git.
- Báo cáo đo kiểm hiệu năng baseline, thời gian failover WAN/Gateway và báo cáo xử lý sự cố.
