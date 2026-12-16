#!/usr/bin/env bash
# Cài công cụ cho lab M00–M03 trên Ubuntu 22.04/24.04 (kể cả WSL2). Chạy: bash env/linux/bootstrap.sh
set -euo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/common.sh"
command -v apt-get >/dev/null || die "Script này chỉ hỗ trợ Ubuntu/Debian."
SUDO=""; [[ $EUID -eq 0 ]] || SUDO="sudo"

PKGS=(iproute2 iputils-ping iputils-tracepath traceroute mtr-tiny ethtool
      tcpdump tshark iperf3 iperf dnsutils bridge-utils jq git python3
      nftables conntrack dnsmasq-base radvd ipcalc frr keepalived)

log "Cài: ${PKGS[*]}"
$SUDO apt-get update
# tshark hỏi có cho người dùng thường bắt gói không; mặc định "không" (chạy capture bằng sudo)
echo "wireshark-common wireshark-common/install-setuid boolean false" | $SUDO debconf-set-selections
$SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y "${PKGS[@]}"
ok "Đã cài xong. Kiểm tra bằng: bash env/linux/verify.sh"
