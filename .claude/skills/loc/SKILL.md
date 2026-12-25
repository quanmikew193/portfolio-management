---
name: loc
description: "Chạy bộ lọc cổ phiếu và cùng người dùng đi từ danh sách máy ra xuống còn 4 mã đáng viết hồ sơ. Dùng khi cần tìm mã, stock screening."
argument-hint: "co-dinh | tet | nguoc-dong"
---

# Lọc cổ phiếu: $ARGUMENTS

Đọc `docs/3-loc-co-phieu.md` mục 3.5 và 3.6 trước.

1. Chọn bộ lọc: `co-dinh` (rổ cố định), `tet` (nhịp 1), `nguoc-dong` (nhịp 2, 3). Không rõ thì chạy `python -m quy lich` xem đang ở nhịp nào.
2. Chạy `python -m quy loc <bộ lọc>`. Kết quả tự lưu trong `ket-qua/`.
3. Kể lại trong 5 dòng: bao nhiêu mã vào, bao nhiêu ra, mã nào 4/4, mã nào có cảnh báo và **vì sao cảnh báo đó quan trọng**. Bộ lọc ngược số đông: nói VN-Index đang cách đỉnh bao nhiêu và bộ lọc có đang mở không (ngưỡng 15%).
4. Hỏi người dùng muốn xem kỹ những mã nào (gợi ý lấy 5–6 mã đầu bảng, không quá 2 mã một ngành). **Riêng bộ lọc cố định: chỉ trình bày theo điểm số, không khuyên chọn mã nào.**
5. Với mỗi mã được chọn, trả lời 6 câu máy không biết bằng tìm web, mỗi câu một dòng có link và ngày. Không tìm thấy thì ghi "chưa thấy". Câu 2 (kiện tụng, gian lận, kiểm toán) dính là đề nghị loại.
6. Cùng người dùng chọn 4 mã (ít nhất 3). Thêm vào cuối file kết quả mục `## Người lọc chốt`: mã được viết hồ sơ, và một câu vì sao bỏ từng mã còn lại. Câu này dùng cho báo cáo.
7. Đề nghị bước tiếp: `/ho-so <MÃ> <nhịp>`, rồi `/dinh-gia` và `/chia-tien`.

Nhắc một lần: bộ lọc chỉ thu hẹp danh sách. Tín hiệu này đã thử trên quá khứ ra sao, có ở `ket-qua/backtest-gan-nhat.md`. Ngưỡng nằm ở `luat.toml` mục [loc]; muốn đổi thì Hưng thử bằng `/model loc`, Quân duyệt.
