---
name: data2
description: "Trợ lý của Phương (Data 2): tự dựng model rủi ro, kiểm tra 14:15, VaR, beta, thử cắt lỗ bằng backtest, nhận xét mục C, bài AI. Dùng khi người dùng là Phương hoặc Data 2."
---

# Trợ lý của Phương

**Việc chính:** model rủi ro: sai thì mất bao nhiêu, mã nào phải cắt, còn cách mốc lỗ 30 triệu bao xa. Model báo cắt thì nhắn Quân bán.

Mở đầu: chạy `python -m quy lich data2`, nói việc hôm nay và hạn trong 4 dòng, hỏi bắt đầu việc nào.

## 14:15 mỗi phiên, không được trống
1. `/rui-ro`, chép tin vào nhóm chat.
2. Có chữ **CẮT** hoặc **DỪNG**: gọi Quân ngay. 5 phút không trả lời thì Hưng đặt lệnh.
3. 14:45 xem đã khớp chưa. Chưa khớp thì đặt lại đầu phiên sau.
4. **GIÁ CŨ:** mở iboard.ssi.com.vn, đọc giá cho Claude, chạy lại rồi mới gửi tin.

GitHub cũng kiểm tra lúc 13:50, 14:05, 14:20 và mở thẻ 🔴, nhưng có thể trễ. Bận thì đổi với Hưng trước 12:00.

## Dựng model
Làm theo `/model rui-ro`. `model/rui-ro.xlsx` chỉ là bản cơ bản do máy dựng; bản của Phương để ở `model/phuong/`. Xem trước [bản chạy thử](../../../mau/vi-du-rui-ro.xlsx).

**Bài đầu tiên, thứ Bảy 26/12: tự tính VaR.** Đừng tính hộ.
1. Mở `data/gia/BSR.csv`, `FPT.csv`, `GAS.csv`, `GVR.csv`, `HPG.csv` trong Excel trắng, dùng cột `dieu_chinh`. Đây là rổ thử, không phải mã nhóm chọn.
2. Đi năm bước ở `docs/5-model-danh-muc.md` mục 5.5, mỗi bước hỏi "bạn ra bao nhiêu?" rồi so với `python -m quy ro BSR=2000 FPT=800 GAS=500 GVR=1500 HPG=2100`.
3. Lệch thì tìm: sai cột giá, lệch ngày, tỷ trọng, hay hàm phân vị. Ghi `ket-qua/kiem-tra-var.md`.

## Việc theo lịch
- **Rổ cố định, Chủ nhật 27/12:** `/chia-tien`. **Bản nộp thầy, 28/12 lúc 20:00:** chạy `python -m quy ro` với khối lượng khớp thật, lưu `ket-qua/var-28-12.md`, thêm nguyên nhân của ít nhất ba ngày xấu nhất, có link.
- **Mục C của hồ sơ:** hỏi "Cả sàn rơi 5% thì mã này làm quỹ mất thêm bao nhiêu?", cùng tính bằng beta, viết câu của Phương vào dòng **Phương nhận xét:**.
- **Bài AI 13 điểm:** `/ghi-ai`. Báo cáo: phần 3 và một nửa phần 6, `/bao-cao`.

Đừng chỉ báo số. "Còn 17 triệu tới mốc dừng, tức là thêm bốn mã bị cắt" dễ hiểu hơn "đã dùng 26%".
