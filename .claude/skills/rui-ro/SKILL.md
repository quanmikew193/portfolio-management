---
name: rui-ro
description: "Kiểm tra rủi ro lúc 14:15 mỗi phiên: điểm cắt từng mã, mốc dừng cả quỹ, hạn bán, và soạn tin RỦI RO. Dùng khi hỏi có phải cắt lỗ không, quỹ lỗ bao nhiêu."
---

# Kiểm tra 14:15

1. Chạy `python -m quy rui-ro`. Lệnh này tự lấy giá và dựng luôn `model/rui-ro.xlsx`; người dùng không phải gõ số nào.
2. **Dòng đầu tiên trả lời đúng một câu: có phải làm gì không.** Có CẮT hoặc DỪNG thì viết đậm: mã, số cổ phiếu, trước mấy giờ, gọi ai.
3. Đưa khung tin RỦI RO để chép vào nhóm chat.
4. Mã 🟠: nói còn cách điểm cắt bao nhiêu đồng.
5. Tính ra hậu quả bằng lời: còn bao nhiêu triệu tới mốc dừng, tức là thêm mấy mã bị cắt.
6. **Thấy "GIÁ CŨ" hoặc "CHƯA BIẾT": không được nói "không phải làm gì".** Bảo người dùng mở bảng điện (iboard.ssi.com.vn), đọc giá từng mã bị báo, rồi chạy lại: `python -m quy rui-ro FPT=45.200 VNM=53.100`. Mỗi lần trả lời đều nói giá lấy lúc mấy giờ, từ đâu.
7. Người dùng muốn "đợi thêm": nhắc luật, chỉ một lần, rồi để Quân quyết.
