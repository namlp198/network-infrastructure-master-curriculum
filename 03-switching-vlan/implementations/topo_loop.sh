#!/usr/bin/env bash
# Ba switch nối tam giác, chạy STP của kernel. h1 (10.50.0.1) ở sw1, h2 (10.50.0.2) ở sw3.
# Dùng: sudo bash topo_loop.sh up [STP 0|1] | down
# CẢNH BÁO: STP=0 tạo broadcast storm thật (tốn CPU). Chỉ chạy vài giây rồi "down".
set -euo pipefail
down() { for n in sw1 sw2 sw3 h1 h2; do ip netns del "nilab-$n" 2>/dev/null || true; done; }
link() { ip link add "$2" netns "nilab-$1" type veth peer name "$4" netns "nilab-$3"; }
up() {
  down
  for n in sw1 sw2 sw3 h1 h2; do ip netns add "nilab-$n"; ip -n "nilab-$n" link set lo up; done
  i=1
  for s in sw1 sw2 sw3; do
    ip -n "nilab-$s" link add br0 address "02:00:00:00:00:0$i" type bridge stp_state "${1:-1}" forward_delay 400
    ip -n "nilab-$s" link set br0 up
    i=$((i + 1))
  done
  link sw1 to2 sw2 to1
  link sw2 to3 sw3 to2
  link sw3 to1 sw1 to3
  link h1 eth0 sw1 host
  link h2 eth0 sw3 host
  for pair in sw1:to2 sw1:to3 sw1:host sw2:to1 sw2:to3 sw3:to2 sw3:to1 sw3:host; do
    ip -n "nilab-${pair%:*}" link set "${pair#*:}" master br0 up
  done
  for n in 1 2; do
    ip -n "nilab-h$n" link set eth0 up
    ip -n "nilab-h$n" addr add "10.50.0.$n/24" dev eth0
  done
}
case "${1:-}" in
  up) shift; up "$@" ;;
  down) down ;;
  *) echo "Dùng: sudo bash topo_loop.sh up [0|1] | down" >&2; exit 2 ;;
esac
