<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Project 03 — Zero-Trust & Secure Enterprise Architecture

### Bài toán
Xây dựng hạ tầng mạng đa vùng bảo mật cao cấp với hệ thống chứng chỉ số nội bộ (Internal PKI), xác thực truy cập cổng 802.1X, truy cập từ xa phân quyền theo vai trò và giám sát an ninh liên tục.

### Yêu cầu kỹ thuật
- Phân vùng chặt chẽ: Internal, Core Servers, DMZ, IoT/Untrusted, Guest và Management Zone trên cụm tường lửa HA (Active/Standby) theo nguyên tắc Default-Deny cả Ingress lẫn Egress.
- Triển khai **Internal CA 2 tầng** (`step-ca`/OpenSSL), áp dụng HTTPS chuẩn và **mTLS** cho dịch vụ nội bộ, cùng **802.1X EAP-TLS (FreeRADIUS)** gán VLAN động tại tầng truy cập.
- Thiết kế Remote Access VPN phân quyền chi tiết theo nhóm vai trò kèm Jump Host quản trị.
- Thu thập Syslog, Flow telemetry và tích hợp IDS/IPS (Suricata) kèm kiểm chứng offline quy tắc lọc bằng Batfish hoặc kiểm toán bề mặt bằng Nmap.

### Deliverables
- Hồ sơ kiến trúc bảo mật, thiết kế PKI lifecycle và Zone/Conduit Flow Matrix.
- Cấu hình Firewall HA, RADIUS, Internal CA và kịch bản kiểm chứng tuân thủ.
- Báo cáo kiểm thử xâm nhập/kiểm toán bề mặt hợp lệ trong lab và Sổ tay vận hành ứng cứu sự cố (Operational & Incident Runbook).
