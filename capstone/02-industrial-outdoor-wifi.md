<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Project 02 — Industrial Outdoor Mobility Wi-Fi

### Bài toán
Thiết kế, triển khai và đo kiểm mạng Wi-Fi ngoài trời (hoặc khuôn viên kho bãi rộng) có trục cáp quang backbone và nhiều AP phục vụ các phương tiện/thiết bị đầu cuối di chuyển liên tục.

### Yêu cầu kỹ thuật
- Khảo sát hiện trường (Site survey), tính toán vùng phủ chồng lấn (`-67 dBm`), bố trí vị trí AP và quy hoạch kênh/công suất phát không nhiễu ACI.
- Thiết kế trục uplink dự phòng (LACP / RSTP hoặc định tuyến L3 tới điểm gom).
- Cấu hình bảo mật (WPA2/WPA3-Enterprise hoặc WPA3-SAE + PMF), tách SSID/VLAN quản trị và bật `802.11k/v/r`.
- Tinh chỉnh WMM QoS (RFC 8325) và kiểm soát multicast/broadcast trên không trung.
- Đo thực nghiệm dọc theo tuyến di chuyển: RSSI/SNR, airtime utilization, **thời gian gián đoạn roaming bằng luồng UDP sequence-number** và thông lượng/độ trễ dưới tải nền.

### Deliverables
- Bản đồ bố trí AP, sơ đồ đấu nối quang/PoE budget và bảng quy hoạch RF/kênh.
- Toàn bộ cấu hình AP/Controller/Switch và file `.pcap` bắt gói Monitor Mode chứng minh quá trình Fast Roaming & WMM marking.
- Báo cáo đo kiểm Roaming Interruption, hiệu năng theo tuyến di chuyển và kịch bản chịu lỗi khi mất 1 AP.
