#!/usr/bin/env bash
# Hai "máy" nilab-a (10.10.1.1, fd00:10:1::1) và nilab-b (.2) nối thẳng bằng veth.
# Dùng: sudo bash topo2.sh up [RATE [DELAY [LIMIT]]] | down      ví dụ: up 10mbit 0ms 1000
set -euo pipefail
down() { for n in a b; do ip netns del "nilab-$n" 2>/dev/null || true; done; }
up() {
  down
  ip netns add nilab-a
  ip netns add nilab-b
  ip link add eth0 netns nilab-a type veth peer name eth0 netns nilab-b
  i=1
  for n in a b; do
    ns=nilab-$n
    ip -n "$ns" link set lo up
    ip -n "$ns" link set eth0 up
    ip -n "$ns" addr add "10.10.1.$i/24" dev eth0
    ip -n "$ns" addr add "fd00:10:1::$i/64" dev eth0 nodad
    if [ -n "${1:-}" ]; then
      ip netns exec "$ns" tc qdisc add dev eth0 root netem rate "$1" delay "${2:-0ms}" limit "${3:-1000}"
    fi
    i=$((i + 1))
  done
}
case "${1:-}" in
  up) shift; up "$@" ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo2.sh up [RATE [DELAY [LIMIT]]] | down" >&2; exit 2 ;;
esac
