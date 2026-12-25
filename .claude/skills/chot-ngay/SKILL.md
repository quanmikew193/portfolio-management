---
name: chot-ngay
description: "Chốt giá trị quỹ sau 15:30: ghi sổ, dựng Excel, cập nhật bảng điều khiển, soạn tin KẾT QUẢ. Dùng cuối mỗi phiên."
---

# Chốt ngày

1. Chạy `python -m quy tu-dong`. Sau 15:10 lệnh này tự soát sổ, lấy giá, chốt ngày, dựng cả hai model Excel và bảng điều khiển.
2. Chưa có giá đóng cửa thì nói đợi tới sau 15:30.
3. Đưa khung tin KẾT QUẢ để chép vào nhóm chat.
4. Một câu: hôm nay quỹ hơn hay kém VN-Index, **do mã nào**. Phần cố định lỗ hơn VaR thì nói riêng: ngày này phải vào báo cáo.
5. Lưu theo `/luu`.

Hằng ngày khoảng 15:50 GitHub cũng tự chạy lệnh này. Thấy bảng điều khiển đã có số hôm nay thì chỉ cần kiểm tra và dán tin.
