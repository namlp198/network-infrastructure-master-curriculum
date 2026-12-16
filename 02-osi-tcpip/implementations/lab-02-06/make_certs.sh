#!/usr/bin/env bash
# Tạo CA lab -> Intermediate -> chứng chỉ server (SAN: web.lab, 10.10.1.2). CHỈ dùng trong lab.
# Dùng: bash make_certs.sh <thư mục đích>
set -euo pipefail
out=${1:?cần thư mục đích}
mkdir -p "$out"
cd "$out"
key() { openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out "$1" 2>/dev/null; }
key root.key
openssl req -x509 -new -key root.key -days 30 -subj "/CN=nilab root" -out root.crt \
  -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign"
sign() { # tên, CN, CA ký, phần mở rộng
  key "$1.key"
  openssl req -new -key "$1.key" -subj "/CN=$2" -out "$1.csr"
  openssl x509 -req -in "$1.csr" -CA "$3.crt" -CAkey "$3.key" -CAcreateserial -days 30 \
    -extfile <(printf '%s\n' "$4") -out "$1.crt" 2>/dev/null
}
sign int "nilab intermediate" root $'basicConstraints=critical,CA:TRUE,pathlen:0\nkeyUsage=critical,keyCertSign,cRLSign'
sign server web.lab int $'basicConstraints=CA:FALSE\nkeyUsage=critical,digitalSignature\nextendedKeyUsage=serverAuth\nsubjectAltName=DNS:web.lab,IP:10.10.1.2'
rm -f ./*.csr ./*.srl
openssl verify -CAfile root.crt -untrusted int.crt server.crt
