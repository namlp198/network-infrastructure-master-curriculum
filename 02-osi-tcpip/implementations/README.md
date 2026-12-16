# implementations/ — mã nền cho lab M02

Chỉ dùng thư viện chuẩn Python (≥ 3.10). Test dùng `pktbuild.py` và lời giải lab đọc pcap dùng `read_pcap` bạn viết ở LAB-00-02.

| Thư mục | Cho sẵn | Bạn viết |
|---|---|---|
| `topo3.sh` | h1 — router — h2, có thể thu nhỏ MTU phía h2 | — |
| `lab-02-01/` | `test_ndp.py` | `ndp.py` |
| `lab-02-02/` | `test_tcpanalyze.py` | `tcpanalyze.py` |
| `lab-02-03/` | `test_dnsmsg.py` | `dnsmsg.py` |
| `lab-02-04/` | `test_framing.py` | `framing.py`, client/server TCP và UDP |
| `lab-02-05/` | `test_pmtu.py` | `pmtu.py` |
| `lab-02-06/` | `make_certs.sh`, `test_handshake.py` | `handshake.py` |
| `reference/` | Lời giải tham khảo — **chỉ xem sau khi tự làm** | — |

Kiểm tra bằng lời giải tham khảo: `python tools/check_labs.py`.
