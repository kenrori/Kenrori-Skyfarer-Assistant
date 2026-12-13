#!/usr/bin/env bash
# Chạy toàn bộ kiểm tra trước mỗi lần cập nhật: cú pháp, ESLint, giao diện.
set -e
cd "$(dirname "$0")/.."
F=Kenrori-Skyfarer-Assistant.user.js
echo "== 1. Cú pháp"; node --check "$F" && echo "  OK"
echo "== 2. ESLint (lỗi = dừng, cảnh báo = chỉ báo)"; npx --yes eslint@9 -c eslint.config.mjs "$F"
echo "== 3. Kích thước"; ls -l "$F" | awk '{printf "  %.0f KB\n", $5/1024}'
echo "== 4. Giao diện (390px + 1280px)"; python3 tools/smoke.py
