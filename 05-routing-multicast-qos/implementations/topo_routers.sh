#!/usr/bin/env bash
# h1 ── LAN(br) ── r1(.2), r2(.3) ; r1──r2 ; r1──r3 ; r2──r3 ; r3 ── h2
# Dùng: sudo bash topo_routers.sh up [static] | down
#   static: thêm route tĩnh cơ bản (qua r1). Không có: chỉ địa chỉ, dành cho OSPF/BGP.
set -euo pipefail
NS="h1 lan r1 r2 r3 h2"
down() { for n in $NS; do ip netns del "nilab-$n" 2>/dev/null || true; done; }

addr() { # ns if v4 v6
  ip -n "nilab-$1" addr add "$3" dev "$2"
  ip -n "nilab-$1" addr add "$4" dev "$2" nodad
  ip -n "nilab-$1" link set "$2" up
}
link() { ip link add "$2" netns "nilab-$1" type veth peer name "$4" netns "nilab-$3"; }

up() {
  down
  for n in $NS; do ip netns add "nilab-$n"; ip -n "nilab-$n" link set lo up; done
  for n in r1 r2 r3; do
    ip netns exec "nilab-$n" sysctl -qw net.ipv4.ip_forward=1 net.ipv6.conf.all.forwarding=1 \
      net.ipv4.conf.all.rp_filter=0 net.ipv4.conf.default.rp_filter=0
  done
  ip -n nilab-lan link add br0 type bridge
  ip -n nilab-lan link set br0 up
  for p in h1:eth0:p1 r1:lan:p2 r2:lan:p3; do
    IFS=: read -r n dev port <<<"$p"
    link "$n" "$dev" lan "$port"
    ip -n nilab-lan link set "$port" master br0 up
  done
  addr h1 eth0 10.51.1.10/24 fd00:51:1::10/64
  addr r1 lan  10.51.1.2/24  fd00:51:1::2/64
  addr r2 lan  10.51.1.3/24  fd00:51:1::3/64
  link r1 to2 r2 to1; link r1 to3 r3 to1; link r2 to3 r3 to2; link r3 lan h2 eth0
  addr r1 to2 10.51.12.1/30 fd00:51:12::1/64; addr r2 to1 10.51.12.2/30 fd00:51:12::2/64
  addr r1 to3 10.51.13.1/30 fd00:51:13::1/64; addr r3 to1 10.51.13.2/30 fd00:51:13::2/64
  addr r2 to3 10.51.23.1/30 fd00:51:23::1/64; addr r3 to2 10.51.23.2/30 fd00:51:23::2/64
  addr r3 lan 10.51.3.1/24  fd00:51:3::1/64;  addr h2 eth0 10.51.3.10/24 fd00:51:3::10/64
  for i in 1 2 3; do
    ip -n "nilab-r$i" addr add "10.51.255.$i/32" dev lo
    ip -n "nilab-r$i" addr add "fd00:51:ff::$i/128" dev lo
  done
  ip -n nilab-h1 route add default via 10.51.1.2
  ip -n nilab-h1 -6 route add default via fd00:51:1::2
  ip -n nilab-h2 route add default via 10.51.3.1
  ip -n nilab-h2 -6 route add default via fd00:51:3::1
  if [ "${1:-}" = static ]; then
    ip -n nilab-r1 route add 10.51.3.0/24 via 10.51.13.2
    ip -n nilab-r2 route add 10.51.3.0/24 via 10.51.23.2
    ip -n nilab-r3 route add 10.51.1.0/24 via 10.51.13.1
    ip -n nilab-r1 -6 route add fd00:51:3::/64 via fd00:51:13::2
    ip -n nilab-r2 -6 route add fd00:51:3::/64 via fd00:51:23::2
    ip -n nilab-r3 -6 route add fd00:51:1::/64 via fd00:51:13::1
  fi
}
case "${1:-}" in
  up) shift; up "$@" ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo_routers.sh up [static] | down" >&2; exit 2 ;;
esac
