#!/usr/bin/env bash
# Có mã phải bán, quỹ tới mốc dừng, hoặc không đọc được giá: mở một issue để GitHub gửi thông báo.
# Cùng một việc trong cùng một ngày chỉ báo một lần. Sau 14:45 thì thôi, vì đã hết giờ đặt lệnh.
set -euo pipefail
tep=ket-qua/rui-ro-gan-nhat.md
ngay=$(date +%-d/%-m)
[ "$(date +%H%M)" -lt 1445 ] || { echo "Hết giờ đặt lệnh, không báo"; exit 0; }
[ -f "$tep" ] && grep -q "^# Rủi ro lúc .* ngày $ngay\$" "$tep" || { echo "Hôm nay chưa kiểm tra rủi ro"; exit 0; }
viec=$(sed -n 's/^RỦI RO .*Việc cần làm: //p' "$tep" | head -1)
[ -n "$viec" ] || { echo "::error::Không đọc được dòng Việc cần làm"; exit 1; }
[ "$viec" != "không phải làm gì" ] || { echo "Không phải làm gì"; exit 0; }
tieu="🔴 $ngay: $viec"
tieu="${tieu:0:200}"
da_bao=$(gh issue list --label rui-ro --state all --limit 100 --json title -q '.[].title')
if [[ $'\n'"$da_bao"$'\n' == *$'\n'"$tieu"$'\n'* ]]; then echo "Đã báo rồi: $tieu"; exit 0; fi
gh label create rui-ro --color B3261E --description "Máy báo: có mã phải bán" --force
{ cat "$tep"; printf '\n---\nMáy tự báo. Phương gõ `/rui-ro` xem lại một lần rồi gọi Quân. Bán xong thì đóng thẻ này.\n'; } > /tmp/bao-rui-ro.md
gh issue create --label rui-ro --title "$tieu" --body-file /tmp/bao-rui-ro.md
