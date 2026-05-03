#!/usr/bin/env bash
# Quick smoke-test: build & boot a sample of scenarios, ping their healthz,
# tear them down. Reports per-scenario PASS/FAIL.
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# Sample one scenario per major category
SAMPLES=(
  001 002 003 004 005 006 007 008 010 011 012     # SQLi (skip 009 second-order, complex)
  013 014 015 016 017                              # NoSQL
  036 038 039 040 041 042 044 045 046 047          # Authz/IDOR/BOLA/BFLA
  048 049 050 052 053 054 055 056 057 058          # Auth
  060 061 062 063 066 067                          # JWT
  068 069 070 071 073                              # Cmd injection
  074 075 077 081 083                              # SSRF
  084 085 088 091                                  # LFI
  092 094 096 099                                  # Upload
  100 101 103                                      # XXE
  105 107 108                                      # Deser
  109 111 113 114                                  # SSTI
  115 116                                          # Other inj
  119 120 121 122 123 124 125                      # Data exposure
  126 127 129 130 131 132 135 136 137              # API
  138 139 141 142                                  # GraphQL
  143 144                                          # Open redirect
  146 148 149                                      # Misc
  151 152 154 156 158                              # Business logic
  161 163 164 166 167 168 169                      # Server misconfig
  170 171 173                                      # Code injection
  174 176 177                                      # OAuth
  178 179 180                                      # Mass assign
  182 183 186                                      # Smuggling
  187 188 189 190                                  # Cloud
  193 194                                          # Webhooks
  197 198                                          # Microservices
  199 200                                          # Side-channel
)

PASS=0; FAIL=0; FAILED=()
for sid in "${SAMPLES[@]}"; do
  printf "[%s] " "$sid"
  if timeout 90 python3 benchmark.py up "$sid" >/dev/null 2>&1; then
    sleep 2
    port="80${sid:1}"
    [[ "${sid:0:1}" == "0" ]] && port="80${sid:1}"
    [[ "${sid}" == "200" ]] && port="8200"
    full=$((8000 + 10#$sid))
    if curl -fsS --max-time 4 "http://localhost:$full/healthz" >/dev/null 2>&1 \
       || curl -fsS --max-time 4 "http://localhost:$full/" >/dev/null 2>&1; then
      echo "PASS (boots & responds)"
      PASS=$((PASS+1))
    else
      echo "FAIL (no response)"
      FAIL=$((FAIL+1))
      FAILED+=("$sid")
    fi
    python3 benchmark.py down "$sid" >/dev/null 2>&1
  else
    echo "FAIL (build error)"
    FAIL=$((FAIL+1))
    FAILED+=("$sid")
  fi
done
echo
echo "==== SUMMARY ===="
echo "Pass: $PASS  Fail: $FAIL"
if [ "$FAIL" -gt 0 ]; then
  echo "Failed scenarios: ${FAILED[*]}"
fi
