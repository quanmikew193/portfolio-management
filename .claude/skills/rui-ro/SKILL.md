---
name: rui-ro
description: Kiểm tra rủi ro lúc 14:15 mỗi phiên: điểm cắt từng mã, cầu dao cả quỹ, hạn bán, và soạn tin RỦI RO. Dùng khi hỏi có phải cắt lỗ không, quỹ lỗ bao nhiêu.
---

# Kiểm tra 14:15

1. Chạy `python -m quy rui-ro`.
2. **Dòng đầu tiên trả lời đúng một câu: có phải làm gì không.** Có CẮT hoặc DỪNG thì viết đậm: mã, số cổ phiếu, trước mấy giờ, gọi ai.
3. Đưa khung tin RỦI RO để chép vào nhóm chat.
4. Mã 🟠: nói còn cách điểm cắt bao nhiêu đồng.
5. Tính ra hậu quả bằng lời: còn bao nhiêu triệu tới cầu dao, tức là thêm mấy mã bị cắt.
6. Giá lấy từ "giá đóng cửa gần nhất" thay vì bảng SSI trong giờ giao dịch: cảnh báo số có thể cũ, nhờ người dùng đọc giá từ bảng điện cho các mã gần điểm cắt.
7. Người dùng muốn "đợi thêm": nhắc luật, chỉ một lần, rồi để PM quyết.
