#!/usr/bin/env bash
# Kiểm tra môi trường lab. Chạy: bash env/linux/verify.sh   (thêm sudo để thử tạo namespace)
set -uo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/common.sh"
FAIL=0
for t in ip ss ethtool ping tracepath traceroute mtr tcpdump tshark iperf3 iperf dig jq git python3; do
  if command -v "$t" >/dev/null; then ok "$t"; else warn "thiếu $t"; FAIL=1; fi
done
if [[ $EUID -eq 0 ]]; then
  NS="nilab-verify-$$"
  if ip netns add "$NS" && ip -n "$NS" link add br0 type bridge; then ok "namespace + bridge"; else warn "không tạo được namespace/bridge"; FAIL=1; fi
  ip netns del "$NS" 2>/dev/null
else
  warn "bỏ qua kiểm tra namespace (cần sudo)"
fi
[[ $FAIL -eq 0 ]] && ok "Môi trường đạt." || { warn "Chạy: bash env/linux/bootstrap.sh"; exit 1; }
