<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M12 — Network Automation & NetDevOps

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [12.1](lessons/12.1-python-cho-ky-su-mang.md) | Python cho kỹ sư mạng | khung |
| [12.2](lessons/12.2-quan-tri-cau-hinh-tu-dong-voi-ansible.md) | Quản trị cấu hình tự động với Ansible | khung |
| [12.3](lessons/12.3-model-driven-programmability-telemetry.md) | Model-Driven Programmability & Telemetry | khung |
| [12.4](lessons/12.4-source-of-truth-containerlab-kiem-chung-ci-cd.md) | Source of Truth, Containerlab & Kiểm chứng CI/CD | khung |
| [12.5](lessons/12.5-kien-truc-sdn-trong-thuc-te.md) | Kiến trúc SDN trong thực tế | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-12-01](labs/LAB-12-01.md) | Viết công cụ Python kết nối đồng thời tới toàn bộ router/switch trong lab Containerlab, thu thập trạng thái cổng, bảng láng giềng OSPF/BGP và xuất báo cáo kiểm toán định dạng JSON/Markdown. | khung |
| [LAB-12-02](labs/LAB-12-02.md) | Khai báo danh mục thiết bị, cổng, VLAN và quy hoạch IP vào **NetBox**; viết Ansible Playbook + Jinja2 template kéo dữ liệu qua API NetBox để tự động sinh và đẩy cấu hình FRRouting idempotent. | khung |
| [LAB-12-03](labs/LAB-12-03.md) | Đưa một thay đổi rule tường lửa/ACL vào **Batfish** để kiểm tra tự động câu hỏi *"Sau thay đổi này, vùng Guest có bất kỳ đường nào chạm được vào vùng Management hay không?"* trước khi áp dụng. | khung |
| [LAB-12-04](labs/LAB-12-04.md) | Dùng `gnmic` (hoặc streaming telemetry trên lab hỗ trợ) đẩy chỉ số giao diện thời gian thực vào Prometheus/Grafana và so sánh độ mịn thời gian với SNMP polling chu kỳ 60 giây. | khung |
| [LAB-12-05](labs/LAB-12-05.md) | Thao tác trực tiếp bảng flow của **Open vSwitch** (`ovs-ofctl`) để lập trình hành vi chuyển tiếp và chặn lọc gói theo L2/L3/L4 không dùng quy tắc MAC learning thông thường. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Chuyển dịch từ vận hành cấu hình thủ công từng thiết bị sang mô hình **Network-as-Code**: lấy dữ liệu chuẩn từ Source of Truth, sinh cấu hình tự động, kiểm chứng offline trước khi đẩy xuống mạng và thu thập telemetry bằng giao diện lập trình hiện đại.

### 12.1. Python cho kỹ sư mạng

- Nền tảng Python thực dụng cho hạ tầng: cấu trúc dữ liệu, xử lý ngoại lệ, logging, quản lý môi trường ảo (`venv`/`uv`) và xử lý đồng thời nhiều thiết bị (concurrency).
- Tự động hóa qua CLI/SSH cho thiết bị truyền thống: **Netmiko** / Scrapli, chuẩn hóa đầu ra văn bản phi cấu trúc thành dữ liệu có cấu trúc (TextFSM / TTP) và thư viện đa hãng **NAPALM**.
- Giao tiếp với REST API (`requests` / `httpx`), xử lý dữ liệu định dạng **JSON / YAML** và quản lý thông tin xác thực an toàn (biến môi trường / secret vault — tuyệt đối không hardcode mật khẩu trong Git).

### 12.2. Quản trị cấu hình tự động với Ansible

- Kiến trúc không cần agent của **Ansible** đối với thiết bị mạng; tổ chức Inventory, Group/Host Variables và Playbook.
- Sinh cấu hình chuẩn hóa không sai lệch bằng template **Jinja2**.
- Tính chất **Idempotency** (chạy lại nhiều lần không gây thay đổi thừa), sao lưu cấu hình tự động, so sánh bản thay đổi (`diff`), kiểm tra tuân thủ (compliance audit — ví dụ phát hiện thiết bị nào cấu hình sai NTP/Syslog/ACL) và quy trình rollback.

### 12.3. Model-Driven Programmability & Telemetry

- Vượt qua giới hạn của việc cạo chữ CLI (screen-scraping): mô hình hóa dữ liệu cấu hình và trạng thái bằng **YANG (RFC 7950)** cùng bộ mô hình chuẩn đa hãng **OpenConfig**.
- Các giao thức lập trình thiết bị dựa trên YANG:
  - **NETCONF** (XML qua SSH, hỗ trợ candidate datastore và commit/rollback nguyên tử).
  - **RESTCONF** (JSON/XML qua HTTPS theo phong cách REST).
  - **gNMI (gRPC Network Management Interface)**: giao thức hiệu năng cao qua HTTP/2 + Protobuf cho cả cấu hình lẫn **Streaming Telemetry** thời gian thực; sử dụng công cụ `gnmic` để đăng ký luồng chỉ số đẩy về Prometheus.

### 12.4. Source of Truth, Containerlab & Kiểm chứng CI/CD

- **Source of Truth (SoT) với NetBox hoặc Nautobot:** nơi định nghĩa duy nhất và chính xác danh mục thiết bị, đấu nối cáp, VLAN, IPAM (IPv4/IPv6 prefixes) và ASN — *"Cấu hình thiết bị phải được sinh ra từ SoT, không phải sửa tay trên thiết bị rồi cập nhật lại file Excel"*.
- **Network-as-Code với Containerlab:** định nghĩa toàn bộ topology mạng bằng một file YAML lưu trong Git, dựng lại hoặc hủy lab chỉ bằng một lệnh.
- **Kiểm chứng cấu hình trước khi triển khai với Batfish:** phân tích toán học offline trên file cấu hình để đảm bảo một thay đổi ACL hoặc BGP policy không vô tình cắt đứt kết nối quan trọng trước khi đẩy lên thiết bị thật.
- Xây dựng đường ống **CI/CD cho hạ tầng mạng**: `Git Commit/PR` → `YAML/Jinja2 Lint` → `Render Config từ NetBox` → `Batfish Offline Validation` → `Deploy lên Containerlab & Chạy Pytest kiểm thử kết nối`.

### 12.5. Kiến trúc SDN trong thực tế

- Bản chất của Software-Defined Networking: tách biệt mặt phẳng điều khiển tập trung khỏi mặt phẳng chuyển tiếp và điều phối toàn mạng qua Northbound / Southbound API.
- Nguyên lý bảng dòng chảy **OpenFlow** (thực hành viết flow rule trực tiếp trên **Open vSwitch** để hiểu cơ chế match-action ở data plane); **[Elective]** tìm hiểu các bộ điều khiển truyền thống (OpenDaylight / ONOS).
- Hình thái ứng dụng thành công nhất của SDN trong công nghiệp hiện đại: **Cloud VPC SDN**, **SD-WAN Fabrics**, **Data Center EVPN/Fabric Controllers** và **Controller-based WLAN**.

### Bài lab

1. Viết công cụ Python kết nối đồng thời tới toàn bộ router/switch trong lab Containerlab, thu thập trạng thái cổng, bảng láng giềng OSPF/BGP và xuất báo cáo kiểm toán định dạng JSON/Markdown.
2. Khai báo danh mục thiết bị, cổng, VLAN và quy hoạch IP vào **NetBox**; viết Ansible Playbook + Jinja2 template kéo dữ liệu qua API NetBox để tự động sinh và đẩy cấu hình FRRouting idempotent.
3. Đưa một thay đổi rule tường lửa/ACL vào **Batfish** để kiểm tra tự động câu hỏi *"Sau thay đổi này, vùng Guest có bất kỳ đường nào chạm được vào vùng Management hay không?"* trước khi áp dụng.
4. Dùng `gnmic` (hoặc streaming telemetry trên lab hỗ trợ) đẩy chỉ số giao diện thời gian thực vào Prometheus/Grafana và so sánh độ mịn thời gian với SNMP polling chu kỳ 60 giây.
5. Thao tác trực tiếp bảng flow của **Open vSwitch** (`ovs-ofctl`) để lập trình hành vi chuyển tiếp và chặn lọc gói theo L2/L3/L4 không dùng quy tắc MAC learning thông thường.

### Tiêu chí hoàn thành

- Viết được script Python và Ansible Playbook sạch, có xử lý lỗi, không chứa thông tin nhạy cảm và đảm bảo tính idempotent.
- Tái tạo được trọn vẹn một lab nhiều router từ Git + Source of Truth mà không cần gõ tay bất kỳ lệnh cấu hình lẻ nào trên từng node.
- Giải thích được giá trị của YANG/gNMI và quy trình kiểm chứng cấu hình tự động (CI + Batfish) trong việc ngăn ngừa sự cố do lỗi con người.
