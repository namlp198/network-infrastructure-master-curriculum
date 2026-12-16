<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Project 04 — Deterministic & Secure Industrial (OT) Network

### Bài toán
Thiết kế mạng điều khiển công nghiệp cho dây chuyền gồm PLC, HMI, SCADA/Historian, thiết bị biên (Edge IPC) và kết nối báo cáo an toàn lên mạng IT doanh nghiệp.

### Yêu cầu kỹ thuật
- Phân tầng kiến trúc nghiêm ngặt theo **Purdue Model & IEC 62443** có vùng đệm **Industrial DMZ (Level 3.5)** cắt đứt mọi kết nối trực tiếp giữa IT và vùng PLC.
- Thiết kế mạng vòng dự phòng công nghiệp (MRP/RSTP tối ưu hoặc PRP mô phỏng) và đánh giá thời gian khôi phục liên kết dưới tải chu kỳ ngắn.
- Triển khai giao thức điều khiển/thu thập (Modbus TCP / OPC UA / MQTT over mTLS qua broker đặt tại IDMZ).
- Triển khai đồng bộ thời gian chính xác **IEEE 1588 PTP (`linuxptp`)** và đo sai lệch thời gian dưới tải nghẽn.
- Xây dựng cổng truy cập bảo trì từ xa an toàn cho kỹ sư/nhà thầu đi qua IDMZ Jump Host có giám sát phiên.

### Deliverables
- Sơ đồ kiến trúc mạng OT theo Purdue Model, danh mục tài sản (Asset Inventory) và ma trận giao tiếp Zones & Conduits.
- Cấu hình phân vùng tường lửa OT, cấu hình PTP và kết quả đo jitter/failover time.
- Hướng dẫn vận hành, bảo trì và quy trình thay đổi an toàn cho môi trường nhà máy.
