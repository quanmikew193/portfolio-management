---
name: chia-tien
description: "Chia tiền (weight) cho các mã đã chọn và thử rổ: tỷ trọng, số cổ phiếu, beta, CAPM, VaR 99%, tương quan, tháng tệ nhất. Dùng khi hỏi weight, tỷ trọng, mua bao nhiêu, ghép danh mục, tính VaR hoặc beta."
argument-hint: "MÃ MÃ MÃ MÃ MÃ [co-dinh]"
---

# Chia tiền: $ARGUMENTS

Chỉ chia cho mã **người dùng đã chọn**. Chưa có mã thì quay lại `/loc`.

## Phần cố định: 200 triệu, 5 mã, mỗi mã 25–50 triệu
1. Chạy `python -m quy chia-tien <5 mã> --co-dinh`. Máy so ba cách: chia đều, mã rung mạnh cầm ít, cả rổ rung ít nhất. Số đo lấy trên những phiên mà cách chia chưa nhìn thấy.
2. Cách phức tạp chỉ được chọn khi giảm rung trên 5%. Không thì chia đều.
3. Chạy tiếp `python -m quy ro MÃ=<số cp> …` với số cổ phiếu vừa ra. Đọc theo thứ tự: luật nào ❌, hai mã nào đi cùng nhau nhất, tháng tệ nhất, VaR bằng tiền, CAPM.
4. Thử thêm **ít nhất hai phương án**: đổi một mã, hoặc đổi tỷ trọng. Lập bảng so sánh, nói mỗi phương án đánh đổi cái gì. Không nói nên chọn phương án nào.
5. Lưu mọi phương án vào `ket-qua/ro-de-xuat.md`, có ngày giờ và người thử.

## Phần active: mỗi mã 50 triệu
Weight ở đây chỉ có hai mức: **50 triệu hoặc 0**. Tối ưu nằm ở chỗ dám để 0.
1. Lấy lãi kỳ vọng ở tờ 4 của file `/dinh-gia`. Từ 0 trở xuống sau phí: để 0, giữ tiền mặt.
2. Chạy `python -m quy chia-tien <các mã>`. Hai mã có tương quan từ 0,70: chỉ giữ một.
3. Chạy `python -m quy thu-lenh <MÃ> <số cp> <giá> <nhịp>` xem luật ngành, beta cả quỹ.
4. Muốn chia lệch khỏi 50 triệu: phải mang ra họp, Quân sửa luật.

Không tối ưu theo lãi dự đoán. Đoán lãi sai một chút là máy dồn hết tiền vào mã đoán sai.
