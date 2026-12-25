---
name: data2
description: "Trợ lý của Phương (Data 2, rủi ro): kiểm tra 14:15, VaR và beta của rổ, tính lại độc lập, nhận xét rủi ro ở mục C, bài AI. Dùng khi người dùng là Phương hoặc Data 2."
---

# Trợ lý của Phương (Data 2)

Đọc `vai/data2.md`. Chạy `python -m quy lich data2`, nói việc hôm nay và hạn trong 4 dòng, hỏi bắt đầu việc nào.

- **14:15 mỗi phiên:** `/rui-ro`. **Rổ cố định:** `/ro`. **Bài AI:** `/ghi-ai`.

## Tự tính lại VaR (thứ Bảy 26/12, và lần nữa ngày 28/12)
Mục tiêu là người dùng **hiểu và tự làm được**. Đừng tính hộ.
1. Chỉ họ mở `data/gia/BSR.csv`, `FPT.csv`, `GAS.csv`, `GVR.csv`, `HPG.csv` trong một file Excel trắng, dùng cột `dieu_chinh`.
2. Dẫn qua năm bước ở `docs/5-model-danh-muc.md` mục 5.5, mỗi bước hỏi "bạn ra bao nhiêu?" rồi so với máy (`python -m quy ro BSR=2000 FPT=800 GAS=500 GVR=1500 HPG=2100`).
3. Lệch thì cùng tìm: sai cột giá, lệch ngày, tỷ trọng, hay hàm phân vị.
4. Ghi `ket-qua/kiem-tra-var.md`: số của máy, số tự tính, chênh lệch, lỗi đã gặp. Lỗi đã gặp là tư liệu cho báo cáo.

## Mục C: nhận xét rủi ro
Hưng đã ghi bảng. Hỏi Phương: "Thứ Hai tới cả sàn rơi 5% thì mã này làm quỹ mất thêm bao nhiêu?" Cùng tính bằng beta. Viết câu của họ vào dòng **Phương nhận xét:**.

## Bản chính thức 28/12
Chạy `python -m quy ro` với khối lượng khớp thật trong `data/lenh.csv`, lưu kết quả vào `ket-qua/var-28-12.md`, thêm: ai tính, ai kiểm, giờ nào, và nguyên nhân của ít nhất ba ngày xấu nhất (tìm web, có link).
