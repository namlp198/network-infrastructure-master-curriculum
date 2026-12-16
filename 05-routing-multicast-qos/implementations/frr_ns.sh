#!/usr/bin/env bash
# Chạy FRR (apt install frr) trong namespace router, mỗi router một "pathspace" riêng.
# Dùng: sudo bash frr_ns.sh start <r1|r2|r3> <daemon...> | stop <r1|r2|r3>
#   ví dụ: sudo bash frr_ns.sh start r1 ospfd ospf6d bfdd
#   cấu hình: sudo vtysh -N nilab-r1
set -euo pipefail
cmd=${1:?start|stop}
N="nilab-${2:?tên router}"
shift 2
RUN="/var/run/frr/$N"
case "$cmd" in
  start)
    install -d -o frr -g frr "$RUN" "/etc/frr/$N"
    touch "/etc/frr/$N/vtysh.conf"
    for d in zebra mgmtd "$@"; do
      [ -x "/usr/lib/frr/$d" ] || { [ "$d" = mgmtd ] && continue; echo "thiếu daemon $d" >&2; exit 1; }
      ip netns exec "$N" "/usr/lib/frr/$d" -d -N "$N"
      sleep 0.5
    done
    ;;
  stop)
    # chỉ dừng tiến trình của router này, theo pid file
    for f in "$RUN"/*.pid; do
      [ -e "$f" ] && kill "$(cat "$f")" 2>/dev/null || true
    done
    ;;
  *) echo "start|stop" >&2; exit 2 ;;
esac
