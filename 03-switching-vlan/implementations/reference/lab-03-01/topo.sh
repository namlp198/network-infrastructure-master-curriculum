#!/usr/bin/env bash
# LAB-03-01/03 — lời giải tham khảo. Chỉ xem sau khi tự làm. Dùng: sudo bash topo.sh up|down
# nilab-sw: br0 (VLAN filtering), p1/p2/p3 access 10/20/30, trunk -> nilab-r (router-on-a-stick)
set -euo pipefail
down() { for n in sw r h1 h2 h3; do ip netns del "nilab-$n" 2>/dev/null || true; done; }
up() {
  down
  ip netns add nilab-sw
  ip netns add nilab-r
  ip -n nilab-sw link add br0 type bridge vlan_filtering 1 vlan_default_pvid 0
  ip -n nilab-sw link set br0 up
  for n in 1 2 3; do
    h=nilab-h$n
    vid=$((n * 10))
    ip netns add "$h"
    ip link add eth0 netns "$h" type veth peer name "p$n" netns nilab-sw
    ip -n nilab-sw link set "p$n" master br0 up
    ip netns exec nilab-sw bridge vlan add dev "p$n" vid "$vid" pvid untagged
    ip -n "$h" link set lo up
    ip -n "$h" link set eth0 up
    ip -n "$h" addr add "10.30.$vid.2/24" dev eth0
    ip -n "$h" addr add "fd00:30:$vid::2/64" dev eth0 nodad
    ip -n "$h" route add default via "10.30.$vid.1"
    ip -n "$h" -6 route add default via "fd00:30:$vid::1"
  done
  ip link add eth0 netns nilab-r type veth peer name trunk netns nilab-sw
  ip -n nilab-sw link set trunk master br0 up
  ip -n nilab-r link set eth0 up
  for vid in 10 20 30; do
    ip netns exec nilab-sw bridge vlan add dev trunk vid "$vid"
    ip -n nilab-r link add link eth0 name "eth0.$vid" type vlan id "$vid"
    ip -n nilab-r link set "eth0.$vid" up
    ip -n nilab-r addr add "10.30.$vid.1/24" dev "eth0.$vid"
    ip -n nilab-r addr add "fd00:30:$vid::1/64" dev "eth0.$vid" nodad
  done
  ip netns exec nilab-r sysctl -qw net.ipv4.ip_forward=1 net.ipv6.conf.all.forwarding=1
}
case "${1:-}" in
  up) up ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo.sh up|down" >&2; exit 2 ;;
esac
