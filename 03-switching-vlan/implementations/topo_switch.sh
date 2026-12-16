#!/usr/bin/env bash
# nilab-sw (bridge br0, cổng p1..p3) và nilab-h1..h3 = 10.40.0.1..3 / fd00:40::1..3
# Dùng: sudo bash topo_switch.sh up [snooping 0|1] [querier 0|1] | down
set -euo pipefail
down() { for n in sw h1 h2 h3; do ip netns del "nilab-$n" 2>/dev/null || true; done; }
up() {
  down
  ip netns add nilab-sw
  ip -n nilab-sw link add br0 type bridge mcast_snooping "${1:-1}" mcast_querier "${2:-0}"
  ip -n nilab-sw link set br0 up
  for n in 1 2 3; do
    h=nilab-h$n
    ip netns add "$h"
    ip link add eth0 netns "$h" type veth peer name "p$n" netns nilab-sw
    ip -n nilab-sw link set "p$n" master br0 up
    ip -n "$h" link set lo up
    ip -n "$h" link set eth0 up
    ip -n "$h" addr add "10.40.0.$n/24" dev eth0
    ip -n "$h" addr add "fd00:40::$n/64" dev eth0 nodad
    ip -n "$h" route add 224.0.0.0/4 dev eth0
  done
}
case "${1:-}" in
  up) shift; up "$@" ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo_switch.sh up [snooping] [querier] | down" >&2; exit 2 ;;
esac
