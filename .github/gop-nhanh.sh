#!/usr/bin/env bash
# Gộp nhánh $1 vào main, dựng lại bảng điều khiển, đẩy lên.
set -euo pipefail
nhanh="$1"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
loi_nhan=$(git log -1 --format=%s "origin/$nhanh")
git merge --no-ff --no-commit "origin/$nhanh" || true
# File máy tự viết: hai bên khác nhau thì lấy bản main rồi dựng lại
for f in BANG-DIEU-KHIEN.md assets/quy.svg model/danh-muc-500tr.xlsx model/rui-ro.xlsx ket-qua/rui-ro-gan-nhat.md ket-qua/backtest-gan-nhat.md; do
  if git ls-files -u -- "$f" | grep -q .; then git checkout --ours -- "$f"; git add -- "$f"; fi
done
if git ls-files -u | grep -q .; then
  echo "::error::Hai người sửa cùng một chỗ, cần gộp tay:"; git diff --name-only --diff-filter=U
  git merge --abort; exit 1
fi
python -m unittest -q
python -m quy bang
git add -A
git commit -q -m "$loi_nhan" -m "Gộp từ nhánh $nhanh"
git push origin HEAD:main || { git pull --rebase=merges origin main && git push origin HEAD:main; }
echo "### Đã gộp vào main: $loi_nhan" >> "${GITHUB_STEP_SUMMARY:-/dev/stdout}"
