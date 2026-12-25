---
name: dinh-gia
description: "Dựng model định giá Excel cho một mã và cùng người dùng thay giả định của máy bằng phán đoán có lý do. Dùng khi cần định giá, build model, dự báo lãi quý 4."
argument-hint: "MÃ nhịp, ví dụ: FPT 2"
---

# Định giá: $ARGUMENTS

Đọc `docs/4-dinh-gia-mot-ma.md`.

1. Chạy `python -m quy dinh-gia <MÃ> <nhịp>`. File Excel nằm trong `ho-so/dinh-gia/`.
2. Nói kết quả mặc định trong 4 dòng, kèm câu: đây là số của máy, chưa phải của nhóm.
3. **Soi trước khi tin.** Tự kiểm tra và nói ra điều bất thường:
   - Doanh thu và lãi đi ngược chiều? Lãi khác trên 15% lãi trước thuế?
   - Tiền từ kinh doanh so với lãi dưới 0,8?
   - Ba cách dự báo quý 4 lệch trên 30%?
   - P/E giữa 3 năm có bị kéo bởi giai đoạn hưng phấn hay lãi quá mỏng?
   - Hàng chu kỳ: P/B nói gì?
4. Đi từng ô vàng: hệ số ba kịch bản, chiết khấu P/E, giá mua cao nhất, giá bán, hai xác suất. Mỗi ô hỏi người dùng con số và **một lý do**, phản biện một lần nếu lý do yếu, rồi ghi vào file bằng openpyxl (giữ nguyên công thức ở các ô khác).
5. Ghi xác suất: nói tỷ lệ quá khứ trước, hỏi "điều gì ở mã này làm con số của bạn khác?".
6. Tính lại kết quả sau khi sửa và nói năm điều kiện ở tờ 4: ĐẠT hay TRƯỢT. Trượt thì viết sẵn câu để người viết tự nói ra trong họp.
7. Chép tóm tắt vào A2, A4, A6 của hồ sơ.

Lưu ý khi sửa Excel: file mới lưu bằng openpyxl chưa có giá trị tính sẵn, phải mở bằng Excel mới thấy số. Vì vậy tự tính bằng Python và nói kết quả cho người dùng.
