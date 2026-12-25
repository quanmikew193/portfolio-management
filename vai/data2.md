# Phương · Data 2: rủi ro

**Việc chính:** làm **model rủi ro**: nếu sai thì mất bao nhiêu, mã nào phải cắt, quỹ còn cách mốc lỗ 30 triệu bao xa. Model báo cắt thì nhắn Huy bán.

**Model tự chạy.** Máy lấy lệnh, giá và luật rồi dựng `model/rui-ro.xlsx`, bạn không phải gõ số. Xem trước [bản chạy thử](../mau/vi-du-rui-ro.xlsx). Việc của bạn là đọc kết quả, thấy lạ thì hỏi, và gọi Huy khi phải bán.

**Bạn và Hưng giúp nhau:** Hưng đưa số tiền từng mã cho bạn. Bạn tính lại một lần để bắt lỗi giúp Hưng. Ai bận thì người kia chạy thay.

## Việc của bạn

| Khi | Việc | Gõ |
|---|---|---|
| Thứ Bảy 26/12, 15:00 | Tự tính lại VaR của rổ ví dụ bằng Excel trắng, ghi `ket-qua/kiem-tra-var.md` | `/data2` |
| Chủ nhật 27/12, 16:00 | Beta, VaR, tương quan, tháng tệ nhất của rổ đề xuất và hai rổ thay thế | `/ro` |
| Thứ Hai 28/12, 20:00 | Tính lại trên giá khớp thật: bản chính thức nộp thầy | `/ro` |
| **Mỗi phiên 14:15** | Kiểm tra rủi ro, dán tin RỦI RO | `/rui-ro` |
| Thứ Ba 29/12, 20:00 | Bài AI 13 điểm | `/ghi-ai` |
| Thứ Ba 29/12, 20:00; 5/1 và 12/1, 18:00 | Nhận xét rủi ro ở mục C | `/data2` |
| 15:30 ngày mua: 31/12, 6/1, 13/1 | Kiểm tra điểm cắt của mã mới đã vào bảng | `/rui-ro` |

## 14:15, từng bước

1. Gõ `/rui-ro`. Chép tin RỦI RO vào nhóm chat.
2. Có chữ **CẮT** hoặc **DỪNG**: gắn tên Huy, gọi điện ngay. 5 phút không trả lời thì Hưng đặt lệnh.
3. 14:45 kiểm tra đã khớp chưa. Chưa khớp thì ghi rõ lý do và đặt lại đầu phiên sau.
4. Có mã 🟠 gần điểm cắt: nhắc Huy canh, chưa bán.
5. Có chữ **GIÁ CŨ**: mở [bảng điện](https://iboard.ssi.com.vn), đọc giá cho Claude, chạy lại. Chưa có giá thật thì chưa được dán tin.

GitHub cũng tự kiểm tra ba lần từ 13:50 tới 14:20 và mở thẻ 🔴 khi có mã phải bán. Máy có thể chạy trễ hoặc không đọc được giá, nên **bạn vẫn phải tự kiểm tra lúc 14:15**.

Bận lúc 14:15 thì đổi với Hưng **trước 12:00**. Không ngày nào được trống.

## Cách nghĩ

1. **Hỏi "mất bao nhiêu" trước khi hỏi "lãi bao nhiêu".** Mã nào không trả lời được câu đầu thì chưa bàn câu sau.
2. **Nghĩ tới ngày cả sàn cùng rơi.** Lúc đó tương quan của mọi mã tiến về 1, và lệnh bán của mình xếp sau hàng nghìn người.
3. **VaR là câu mở đầu, không phải câu trả lời.** 99% số ngày lỗ ít hơn mức đó; hãy kể chuyện 1% còn lại.
4. **Ngày xấu nào cũng có tên.** Tìm nguyên nhân 10 ngày xấu nhất của rổ: đó là phần hay nhất của bài viết.

## Tính lại độc lập

Không mở công thức của Hưng. Tải `data/gia/*.csv`, mở Excel trắng, tự làm năm bước ở [5.5](../docs/5-model-danh-muc.md). Ra cùng một số, sai khác dưới 0,01 triệu, là đạt. Khác thì hai bạn ngồi lại tìm chỗ sai, và ghi lại chỗ sai đó.

## Bài AI (13 điểm)

Mẫu có sẵn: `/ghi-ai` tạo file và đi từng bước. Điều kiện để thầy cho điểm: một mã **thật sự được mua vào active**; một khía cạnh; bằng chứng nguyên văn; ít nhất hai con số được kiểm chứng; phản biện; một khung lý thuyết **được gọi tên**.

## Bẫy của vai này

- Báo muộn vì "để xem thêm chút nữa". Luật xét lúc 14:15, không xét lúc 14:40.
- Dùng VaR của cả quỹ khi đề hỏi VaR của danh mục ban đầu.
- Chỉ báo số, không nói hậu quả. "Còn 17 triệu tới mốc dừng, tức là thêm bốn mã bị cắt" dễ hiểu hơn "đã dùng 26%".

## Báo cáo của bạn

Phần 3 Risk identification (13 điểm), một nửa phần 6 (AI). Đọc soát phần 5.
