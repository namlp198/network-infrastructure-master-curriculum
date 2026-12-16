<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M00 — Lab Setup & Core Tooling

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [0.1](lessons/0.1-moi-truong-lab.md) | Môi trường lab | đã viết |
| [0.2](lessons/0.2-cong-cu-quan-sat.md) | Công cụ quan sát | đã viết |
| [0.3](lessons/0.3-cong-cu-do.md) | Công cụ đo | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-00-01](labs/LAB-00-01.md) | Dựng 3 network namespace nối qua Linux bridge, gán IPv4 + IPv6. | đã viết |
| [LAB-00-02](labs/LAB-00-02.md) | Ping giữa các namespace và capture bằng `tcpdump -e` để thấy cả MAC. | đã viết |
| [LAB-00-03](labs/LAB-00-03.md) | Mở file capture trong Wireshark, dùng display filter `icmp \|\| icmpv6 \|\| arp`. | đã viết |
| [LAB-00-04](labs/LAB-00-04.md) | Chạy `iperf3` TCP và UDP, lưu output JSON (`-J`). | đã viết |
| [LAB-00-05](labs/LAB-00-05.md) | Tạo repo Git cho chuỗi lab, commit lab đầu tiên đủ 8 file theo mục 4.3. | đã viết |

## Đề cương (trích giáo trình)


### Mục tiêu

Dựng môi trường lab và dùng thành thạo các công cụ đo, bắt và đọc packet trước khi học giao thức. Mọi module sau đều dựa vào các công cụ này để thu thập bằng chứng.

### 0.1. Môi trường lab

- Cài đặt máy host Linux (Ubuntu LTS) và một hypervisor hoặc Containerlab.
- Network namespace làm "máy ảo siêu nhẹ" cho lab nhỏ.
- Quy ước thư mục lab theo mục 4.3 (README, ip-plan, configs, captures…).
- Git cho cấu hình và kết quả lab.
- Quy tắc lab cô lập: không nối lab vào mạng công ty hoặc Internet khi chưa có firewall.

### 0.2. Công cụ quan sát

- `iproute2`: `ip link`, `ip addr`, `ip route`, `ip neigh`, `ip -s link`.
- `ss -tuanp`.
- `ethtool` và `ethtool -S` (counters), `ethtool -T` (khả năng timestamping).
- Wireshark: capture filter (BPF) và display filter, coloring rules, Follow Stream, Statistics → Conversations/IO Graph, Expert Info.
- `tcpdump`: `-i`, `-nn`, `-e`, `-w/-r`, ring buffer (`-C`, `-W`), lọc theo host/port/proto/VLAN.
- Vị trí capture: trên endpoint, port mirror (SPAN), network tap; hiểu capture ở đâu thì thấy được gì.

### 0.3. Công cụ đo

- `ping`, `ping -M do -s` (kiểm tra MTU).
- `traceroute`, `tracepath`, `mtr`.
- `iperf3` TCP/UDP, `-R`, `-P`, `-b`, `--get-server-output`.
- `dig` / `drill` cho DNS.
- Ghi kết quả đo vào `results.md` kèm điều kiện đo (thời điểm, topology, tải nền).

### Bài lab

1. Dựng 3 network namespace nối qua Linux bridge, gán IPv4 + IPv6.
2. Ping giữa các namespace và capture bằng `tcpdump -e` để thấy cả MAC.
3. Mở file capture trong Wireshark, dùng display filter `icmp || icmpv6 || arp`.
4. Chạy `iperf3` TCP và UDP, lưu output JSON (`-J`).
5. Tạo repo Git cho chuỗi lab, commit lab đầu tiên đủ 8 file theo mục 4.3.

### Tiêu chí hoàn thành

- Bắt được packet đúng vị trí và lọc được theo yêu cầu.
- Phân biệt capture filter và display filter.
- Đo được throughput/RTT và ghi lại điều kiện đo.
- Có repo lab đúng cấu trúc.
