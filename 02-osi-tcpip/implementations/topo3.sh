#!/usr/bin/env bash
# nilab-h1 (10.20.1.2, fd00:20:1::2) — nilab-r — nilab-h2 (10.20.2.2, fd00:20:2::2)
# Dùng: sudo bash topo3.sh up [MTU_PHÍA_H2] | down
set -euo pipefail
down() { for n in h1 r h2; do ip netns del "nilab-$n" 2>/dev/null || true; done; }
up() {
  down
  for n in h1 r h2; do ip netns add "nilab-$n"; ip -n "nilab-$n" link set lo up; done
  ip link add eth0 netns nilab-h1 type veth peer name r1 netns nilab-r
  ip link add eth0 netns nilab-h2 type veth peer name r2 netns nilab-r
  i=1
  for n in h1 h2; do
    ip -n "nilab-$n" link set eth0 up
    ip -n nilab-r link set "r$i" up
    ip -n "nilab-$n" addr add "10.20.$i.2/24" dev eth0
    ip -n "nilab-$n" addr add "fd00:20:$i::2/64" dev eth0 nodad
    ip -n nilab-r addr add "10.20.$i.1/24" dev "r$i"
    ip -n nilab-r addr add "fd00:20:$i::1/64" dev "r$i" nodad
    ip -n "nilab-$n" route add default via "10.20.$i.1"
    ip -n "nilab-$n" -6 route add default via "fd00:20:$i::1"
    i=$((i + 1))
  done
  ip netns exec nilab-r sysctl -qw net.ipv4.ip_forward=1 net.ipv6.conf.all.forwarding=1
  if [ -n "${1:-}" ]; then
    ip -n nilab-r link set r2 mtu "$1"
    ip -n nilab-h2 link set eth0 mtu "$1"
  fi
}
case "${1:-}" in
  up) shift; up "$@" ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo3.sh up [MTU] | down" >&2; exit 2 ;;
esac
