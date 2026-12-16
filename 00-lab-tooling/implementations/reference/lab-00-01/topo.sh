#!/usr/bin/env bash
# LAB-00-01 — lời giải tham khảo. Chỉ xem sau khi tự làm. Dùng: sudo bash topo.sh up|down
# Bridge nằm trong namespace riêng (nilab-sw) nên không đụng cấu hình mạng của máy host.
set -euo pipefail
SW=nilab-sw
down() {
  for ns in "$SW" nilab-h1 nilab-h2 nilab-h3; do ip netns del "$ns" 2>/dev/null || true; done
}
up() {
  down
  ip netns add "$SW"
  ip -n "$SW" link add br0 type bridge
  ip -n "$SW" link set br0 up
  for n in 1 2 3; do
    h=nilab-h$n
    ip netns add "$h"
    # tạo veth thẳng vào hai namespace, không đi qua namespace gốc
    ip link add eth0 netns "$h" type veth peer name "p$n" netns "$SW"
    ip -n "$SW" link set "p$n" master br0 up
    ip -n "$h" link set lo up
    ip -n "$h" link set eth0 up
    ip -n "$h" addr add "10.10.0.1$n/24" dev eth0
    ip -n "$h" addr add "fd00:10::1$n/64" dev eth0 nodad   # nodad: dùng được ngay, chỉ cho lab cô lập
  done
}
case "${1:-}" in
  up) up ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo.sh up|down" >&2; exit 2 ;;
esac
