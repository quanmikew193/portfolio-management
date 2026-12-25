---
name: ho-so
description: "Tạo và cùng người dùng viết hồ sơ một mã (mục A, 8 phần) với số liệu thật và nguồn. Dùng khi viết hồ sơ hoặc memo về một cổ phiếu."
argument-hint: "MÃ nhịp, ví dụ: FPT 2"
---

# Hồ sơ một mã: $ARGUMENTS

Tham số: mã và nhịp (0 = cố định, 1, 2, 3). Thiếu thì hỏi.

1. Chạy `python -m quy ho-so <MÃ> <nhịp>`, rồi đọc `ho-so/so-lieu/<MÃ>-<ngày>.md` mới nhất. Ngành bị cấm thì dừng và nói lý do.
2. Nói với người dùng **ba con số lạ nhất** trong bảng và vì sao chúng đáng hỏi. Đây là chỗ bắt đầu, không phải tóm tắt công ty.
3. Đi theo thứ tự này, mỗi lần một mục, không làm cả tám mục một lượt:
   - **A3 trước tiên.** Tìm web: vì sao bị bán (hoặc vì sao đang khỏe, với nhịp 1), ai bán. Có link và ngày.
   - **A2.** Điền từ bảng số liệu. Hàng chu kỳ hoặc lãi đột biến thì nói bằng P/B.
   - **A4.** Đề nghị chạy `/dinh-gia`. Tìm dự báo quý 4 của công ty chứng khoán trong 60 ngày gần nhất.
   - **A5.** Xem phần "tháng 1 năm ngoái công bố gì" trong bảng số liệu, đề xuất các ngày có thể có tin. Báo cáo quý 4 sau 26/1 không tính. Ghi rõ ngày nào là chắc, ngày nào là đoán theo năm ngoái.
   - **A7.** Hỏi: "Điều gì xảy ra thì bạn thừa nhận mình sai?" Người dùng trả lời, giúp họ biến thành điều đo được.
   - **A1, A8.** Hỏi để người dùng nói bằng miệng, rồi viết gọn lại theo lời họ.
   - **A6.** Lấy từ file định giá.
4. Mỗi mục xong thì ghi vào file và xóa chữ CHƯA ĐIỀN của mục đó. Số nào cũng kèm nguồn, ngày.
5. Cuối cùng tự soát 8 mục như Quân sẽ soát, nói thẳng mục nào yếu nhất.

Với nhịp 1: "Tết đến" không phải luận điểm. Phải có chuyện riêng của công ty trong 31/12–15/1.
Với mã cố định: không có giá bán và điểm cắt; trọng tâm là chịu được một tháng xấu.
