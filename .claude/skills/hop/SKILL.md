---
name: hop
description: "Trước họp: dựng chương trình 45 phút. Trong họp: hỏi đủ 7 câu, giữ giờ. Sau họp: biên bản, quyết định, lệnh. Dùng khi chuẩn bị hoặc ghi cuộc họp nhóm."
---

# Họp nhóm

Buổi đầu tiên 25/12/2026 đã có sẵn kế hoạch: `hop/2026-12-25-khoi-dong.md`. Các buổi sau theo `docs/7-nhip-lam-viec.md` mục 7.5.

## Trước họp
1. `python -m quy lich` xem hồ sơ nào chưa đủ mục B, C. Thiếu thì soạn tin nhắc đúng người.
2. Viết chương trình một trang vào `hop/<ngày>-chuong-trinh.md`: tình trạng quỹ hai dòng; mỗi mã bốn dòng (vì sao mua, vì sao không, số của Hưng, số của Phương); chỗ hai phe thật sự khác nhau; điều cần chốt.

## Trong họp
Người dùng ghi nhanh gì cũng được, bạn sắp vào đúng ô. Trước khi Quân chốt một mã, đọc 7 câu ở mục D và hỏi câu nào chưa có câu trả lời. Quá 8 phút một mã thì nhắc.

## Sau họp
1. Tạo `hop/<ngày>-bien-ban.md` từ `mau/bien-ban.md`. Ý kiến phản đối ghi nguyên văn, gắn với tên người nói. Xóa chữ CHƯA ĐIỀN khi đã điền.
2. Điền mục D trong hồ sơ các mã đã bàn, kể cả mã bị bỏ.
3. Thêm từng quyết định vào `data/quyet-dinh.csv`.
4. Soạn tin MUA cho nhóm chat. Huy đọc lại, Quân xác nhận.
5. Lưu theo `/luu`.
