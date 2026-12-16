#!/usr/bin/env bash
# Nghẽn 10 Mbit/s ở egress r2 của topo3 (M02). Dùng: sudo bash qos.sh pfifo|prio|fq_codel
set -euo pipefail
T="ip netns exec nilab-r tc"
# tắt GSO/TSO để hàng đợi thấy gói cỡ MTU
for p in h1:eth0 r:r1 r:r2 h2:eth0; do
  ip netns exec "nilab-${p%:*}" ethtool -K "${p#*:}" tso off gso off gro off >/dev/null
done
$T qdisc del dev r2 root 2>/dev/null || true
$T qdisc add dev r2 root handle 1: htb default 20
$T class add dev r2 parent 1: classid 1:1 htb rate 10mbit ceil 10mbit
case "${1:-}" in
  pfifo|fq_codel)
    $T class add dev r2 parent 1:1 classid 1:20 htb rate 10mbit ceil 10mbit
    if [ "$1" = pfifo ]; then $T qdisc add dev r2 parent 1:20 pfifo limit 1000
    else $T qdisc add dev r2 parent 1:20 fq_codel; fi
    ;;
  prio)
    $T class add dev r2 parent 1:1 classid 1:10 htb rate 1mbit ceil 2mbit prio 0
    $T class add dev r2 parent 1:1 classid 1:20 htb rate 9mbit ceil 10mbit prio 1
    $T qdisc add dev r2 parent 1:10 pfifo limit 100
    $T qdisc add dev r2 parent 1:20 pfifo limit 1000
    $T filter add dev r2 parent 1: protocol ip u32 match ip tos 0xb8 0xfc flowid 1:10
    ;;
  *) echo "Dùng: sudo bash qos.sh pfifo|prio|fq_codel" >&2; exit 2 ;;
esac
