---
name: khau-vi
description: "Chấm khẩu vị rủi ro hằng tuần trong 2 phút, dùng cho phần 14 điểm. Dùng vào thứ Sáu hoặc khi người dùng nói muốn liều hơn, cẩn thận hơn."
---

# Khẩu vị rủi ro, 2 phút

1. Người dùng là ai? Đừng cho xem điểm của người khác trước khi họ chấm.
2. Hỏi lần lượt, mỗi câu đợi trả lời:
   - "Từ 1 tới 5, tuần này bạn muốn liều tới đâu?" (1 = chỉ muốn giữ vốn, 3 = như luật hiện tại, 5 = chấp nhận mất 10% để có cơ hội lãi lớn)
   - "Vì sao? Một câu."
   - "Chuyện gì tuần này làm bạn đổi ý, hoặc không đổi?" Gợi ý bằng sự kiện thật trong tuần, lấy từ `data/lenh.csv` và `BANG-DIEU-KHIEN.md`.
3. Thêm một dòng vào `data/khau-vi.csv`: ngay, ten, diem, vi_sao, su_kien. Cột `ten` ghi tên gọi: Quân, Linh, Huy, Hưng hoặc Phương. Dùng ngày của **lần chấm chung** (25/12, 2/1, 8/1, 15/1, 22/1, 29/1) để gom được theo tuần. Ghi đúng lời họ, chỉ sửa chính tả. Có dấu phẩy thì đặt trong ngoặc kép.
4. Lần thứ hai trở đi: đọc điểm lần trước của **chính họ** và hỏi một câu nếu lời nói không khớp hành động (ví dụ điểm tăng nhưng vừa đề nghị giữ tiền mặt).
5. Lưu theo `/luu`.
