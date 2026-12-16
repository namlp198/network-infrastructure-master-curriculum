# Môi trường lab

| Nền | Lệnh (từ thư mục gốc repo) |
|---|---|
| Windows 10/11 | `powershell -ExecutionPolicy Bypass -File env\windows\setup-wsl2.ps1` |
| Ubuntu 22.04/24.04 | `bash env/linux/bootstrap.sh` rồi `sudo bash env/linux/verify.sh` |

## WSL2 làm được gì và không làm được gì

| Được | Không (cần máy/thiết bị Linux thật) |
|---|---|
| Network namespace, veth, bridge, VLAN sub-interface, routing, nftables | Wi-Fi monitor mode (M06) |
| tcpdump/tshark trên interface ảo, iperf3, `tc` (tùy module kernel) | PTP hardware timestamping (M11, M13) |
| Containerlab (cần Docker) | Đo hiệu năng NIC thật, `ethtool` trên cổng vật lý |

Số đo throughput/latency trong WSL2 và namespace chỉ phản ánh máy ảo và CPU, **không** phải mạng thật; ghi rõ điều này trong `results.md`.

Đã thử trên WSL2 kernel 6.18 (Ubuntu 24.04): namespace, veth, bridge và `tc` với `netem`, `htb`, `fq_codel` chạy được; `tc ... cake` **không** chạy (cần máy Linux thật hoặc kernel có `sch_cake`).

## Quy tắc an toàn

- Lab chạy trong namespace hoặc mạng cô lập. Script lab chỉ tạo/xóa namespace có tiền tố `nilab-`.
- Không quét hoặc bắt gói trên mạng bạn không có quyền.
