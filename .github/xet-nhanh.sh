#!/usr/bin/env bash
# Trả lời: nhánh $1 có được tự gộp vào main không.  In ra gop=co hoặc gop=khong.
set -euo pipefail
nhanh="origin/$1"
ra="${GITHUB_OUTPUT:-/dev/stdout}"
tom="${GITHUB_STEP_SUMMARY:-/dev/stdout}"
goc=$(git merge-base main "$nhanh")
doi=$(git diff --name-only "$goc" "$nhanh")
if [ -z "$doi" ]; then echo "Nhánh không có gì mới." >> "$tom"; echo "gop=khong" >> "$ra"; exit 0; fi
duoc='^(ho-so|hop|bang-chung|bao-cao|ket-qua|model)/|^data/(gia/[A-Z0-9]+\.csv|(lenh|gia-tri|khau-vi|dong-gop|quyet-dinh)\.csv|(hoi-thay|luat-san-ao)\.md)$|^BANG-DIEU-KHIEN\.md$|^assets/quy\.svg$'
ngoai=$(printf '%s\n' "$doi" | grep -Ev "$duoc" || true)
xoa=$(git diff --name-only --diff-filter=D "$goc" "$nhanh" | grep -v '\.gitkeep$' || true)
if [ -n "$ngoai" ] || [ -n "$xoa" ]; then
  { echo "### Đợi Quân duyệt"; [ -n "$ngoai" ] && printf 'Đụng tới luật, code hoặc tài liệu:\n%s\n' "$ngoai"; [ -n "$xoa" ] && printf 'Có xóa file:\n%s\n' "$xoa"; echo "Mở pull request từ nhánh $1 để Quân xem."; } >> "$tom"
  echo "::notice::Nhánh $1 cần Quân duyệt, chưa tự gộp"
  echo "gop=khong" >> "$ra"; exit 0
fi
echo "gop=co" >> "$ra"
