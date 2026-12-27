# 5. Build model danh mục

File [model/danh-muc-500tr.xlsx](../model/danh-muc-500tr.xlsx) là **file Excel sẽ nộp thầy**. Nó được dựng lại từ dữ liệu trong repo mỗi khi gõ `/chot-ngay`, và mọi kết quả trong đó là công thức sống: bấm vào ô nào cũng thấy cách tính.

> **Quy tắc vàng:** không gõ tay vào file Excel. Muốn đổi thì sửa `luat.toml` hoặc `data/*.csv` rồi dựng lại. Tới 31/1/2027 mới khóa thành bản nộp. Muốn thử nghiệm thì lưu bản sao ra ngoài repo.

Hưng giữ file này đúng. Phương **tính lại độc lập** những con số nộp thầy, bằng cách tự làm từ đầu, không mở công thức của Hưng.

## 5.1 Bản đồ các tờ

| Tờ | Trả lời | Lấy từ |
|---|---|---|
| 1 Luật | Các con số và giả định | `luat.toml` |
| 2 Giá, 3 Lợi suất | Giá điều chỉnh từ 2/1/2024 và lợi suất ngày | VNDirect |
| 4 Cố định | Tỷ trọng, beta, kỳ vọng CAPM, VaR riêng từng mã | `data/lenh.csv` |
| 5 VaR | VaR 99% một ngày của cả rổ | Tờ 3, 4 |
| 6 Lệnh, 7 Vị thế | Đã mua bán gì, lãi lỗ từng mã | `data/lenh.csv` |
| 8 Giá trị | Quỹ so với VN-Index mỗi phiên | `data/gia-tri.csv` |
| 9 CAPM và thực tế | Kỳ vọng so với thực tế, tách phần thị trường và phần chọn mã | Tờ 4, 8 |
| 10 Kịch bản | Thị trường giảm bao nhiêu thì vỡ trần lỗ | Tờ 4 |
| 11–14 | Khẩu vị, quyết định, đóng góp, nguồn | `data/*.csv` |

Trước 28/12 file đang dùng **rổ ví dụ** (năm mã đầu bảng chữ cái qua bộ lọc) để công thức có số, và tự ghi chữ VÍ DỤ. Có lệnh thật thì tự đổi.

## 5.2 Từ giá tới lợi suất

- Dùng **giá điều chỉnh**. Khi công ty chia cổ tức, giá tụt đúng bằng cổ tức; nếu dùng giá thô thì ngày đó thành một ngày lỗ giả và VaR sai. SAB chốt quyền cổ tức 3.000 đồng đúng ngày 28/12, nên lỗi này sẽ xảy ra ngay ngày đầu nếu không để ý.
- Lợi suất ngày = giá hôm nay ÷ giá hôm trước − 1.
- Tất cả các mã phải cùng ngày. Phiên một mã không khớp thì giữ giá phiên trước, lợi suất bằng 0.

## 5.3 Beta

**Ý nghĩa:** VN-Index đổi 1% thì mã này thường đổi bao nhiêu.

`=SLOPE(lợi suất của mã; lợi suất VN-Index)`, dữ liệu ngày từ 2/1/2024.

Beta của rổ = tổng (tỷ trọng × beta từng mã). Tờ 4 kiểm tra lại bằng cách thứ hai: tính lợi suất cả rổ mỗi ngày rồi lấy SLOPE. Hai số phải bằng nhau.

*Câu cần viết trong báo cáo:* beta dưới 1 không có nghĩa là an toàn. Nó chỉ nói về phần rủi ro đi cùng thị trường; phần riêng của công ty không nằm trong beta.

## 5.4 Lợi nhuận kỳ vọng theo CAPM

**E(R) = Rf + beta × (E(Rm) − Rf)**

| Đầu vào | Nhóm dùng | Vì sao |
|---|---|---|
| Rf | 4,51% − 2,56% = **1,95%** | [Lợi suất trái phiếu chính phủ 10 năm](https://thoibaotaichinhvietnam.vn/giao-dich-trai-phieu-chinh-phu-tang-gan-60-trong-tuan-ap-cuoi-nam-208827.html) còn chứa rủi ro vỡ nợ quốc gia. Phải trừ ra, vì phần bù bên dưới đã tính rủi ro quốc gia rồi |
| E(Rm) − Rf | **8,13%** | [Damodaran, Việt Nam xếp hạng Ba2](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html), cập nhật 5/1/2026 |
| Kỳ hạn | 31 ngày: nhân 31/365 | Vì CAPM cho ra lợi nhuận một năm |

Tờ 4 đặt **ba cách chọn đầu vào** cạnh nhau. Với rổ ví dụ beta 0,95: 9,7%, 12,3% và 11,3% một năm. Cho một tháng thì cả ba chỉ quanh 0,8% tới 1,0%. Điều này rất đáng viết: tranh cãi về đầu vào làm con số năm đổi 2–3 điểm %, nhưng so với biến động thật của một tháng (có thể ±10%) thì gần như không đổi gì.

Hưng khóa đầu vào trước 20:00 ngày 30/12, Quân duyệt. Từ đó không đổi nữa.

## 5.5 VaR lịch sử 99%, một ngày

**Câu hỏi:** trong 100 ngày thì ngày tệ nhất, rổ này mất từ bao nhiêu?

1. Lấy tỷ trọng năm mã **tại ngày 28/12**, theo giá khớp thật.
2. Với mỗi ngày từ đầu 2024: lợi suất rổ = tổng (tỷ trọng × lợi suất từng mã hôm đó). Tức là cho danh mục hôm nay sống lại từng ngày trong quá khứ.
3. Xếp khoảng 741 lợi suất từ xấu tới tốt.
4. Lấy phân vị 1%: `=-PERCENTILE(cột lợi suất rổ; 1%) × giá trị rổ`.
5. Tự kiểm: với 741 số, vị trí là 740 × 1% + 1 = 8,4. VaR phải nằm giữa ngày xấu thứ 8 và thứ 9.

**Ba câu thầy muốn đọc sau con số**
- *Vượt VaR thì mất bao nhiêu?* Trung bình của các ngày vượt (expected shortfall), tờ 5.
- *VaR này thiếu gì?* Nó chỉ biết những gì đã xảy ra từ 2024; nó giả định bán được ngay, trong khi phần cố định bị khóa cả tháng; và biên độ sàn 7% làm cú sập bị chia ra nhiều ngày.
- *Thực tế có vượt không?* Tờ 8 đánh dấu ngày nào phần cố định lỗ hơn VaR. 23 phiên thì kỳ vọng 0,2 lần. Vượt 2 lần trở lên là model đang nhẹ tay với rủi ro hiện tại.

**Đa dạng hóa bằng số:** cộng VaR riêng của năm mã rồi so với VaR cả rổ. Rổ ví dụ giảm được 24%. Đó là phần rủi ro riêng đã xóa; phần còn lại phần lớn là rủi ro hệ thống.

## 5.6 Kỳ vọng so với thực tế

Tờ 9 tách lãi lỗ thật của từng mã:

> Thực tế = **phần do thị trường** (Rf + beta × mức thị trường thật vượt Rf) + **phần do chọn mã** (alpha)

Ví dụ: mã có beta 0,6, VN-Index giảm 5% trong kỳ, mã giảm 1%. Thị trường kéo xuống khoảng 3%, vậy phần chọn mã là +2%. Lỗ nhưng chọn đúng. Hưng phải tìm lý do có ngày và nguồn cho phần chọn mã của từng mã.

## 5.7 Kiểm tra trước khi tin một con số

| Kiểm tra | Cách làm | Ai |
|---|---|---|
| Giá đúng | So 12 mã với bảng giá SSI, lệch quá 0,5% thì tìm lý do | Hưng, thứ Bảy 26/12 |
| Beta đúng | Hai cách tính ở tờ 4 bằng nhau | Máy |
| VaR đúng | Phương tự làm lại bằng Excel trắng: tải `data/gia/*.csv`, tự tính tới bước 4 | Phương, thứ Bảy 26/12, và một lần nữa ngày 28/12 |
| Tiền đúng | Tờ 7: tổng lãi lỗ từng mã = lãi lỗ cả quỹ; tiền mặt khớp với tài khoản game | Máy và Hưng, thứ Sáu hằng tuần |
| Sổ lệnh đúng luật | `/chot-ngay` soát theo `luat.toml` mỗi ngày; chỗ sai hiện ❌ trên bảng điều khiển | Máy, Hưng sửa |

Lệch với tài khoản game thì **số của game thắng**, rồi tìm lý do (thường là phí hoặc cổ tức).

## 5.8 Từ nay tới bản nộp

1. **28/12, 20:00:** tính lại beta và VaR trên giá khớp thật, lưu `ket-qua/var-28-12.md`. Đây là bản chính thức của đề.
2. **Mỗi phiên, 15:30:** `/chot-ngay` ghi giá trị và dựng lại file.
3. **29–31/1:** dựng lần cuối, điền các ô vàng còn trống (giải thích từng mã ở tờ 9, nguyên nhân 10 ngày xấu ở tờ 5), Phương tính lại độc lập, ghi biên bản vào `ket-qua/khoa-excel.md`, rồi khóa.

## 5.9 Máy tự làm gì, người làm gì

| Model | Máy tự làm | Người vẫn phải làm |
|---|---|---|
| Danh mục (`model/danh-muc-500tr.xlsx`) | 15:50 mỗi phiên: lấy giá, ghi giá trị quỹ, dựng lại file | Quân ghi lệnh đã khớp. Hưng so với tài khoản game mỗi thứ Sáu |
| Rủi ro (`model/rui-ro.xlsx`) | 13:50, 14:05, 14:20: lấy giá, xét điểm cắt, mốc dừng, hạn bán; có mã phải bán thì mở thẻ 🔴. 15:50 dựng lại theo giá đóng cửa | Phương kiểm tra lại lúc 14:15, gọi Quân. Quân đặt lệnh |
| Định giá (`ho-so/dinh-gia/`) | `/dinh-gia` lấy 12 quý báo cáo, P/E, P/B, tính ba kịch bản | Linh và Huy điền ô ĐIỀN: hệ số, chiết khấu, giá mua, giá bán, xác suất, kèm lý do |

Giờ GitHub chạy có thể trễ 5 tới 20 phút, có hôm bỏ một lượt. Vì vậy máy chỉ giúp nhắc, không thay việc canh 14:15.

Muốn chạy ngay thì gõ `python -m quy tu-dong`: trong phiên nó kiểm tra rủi ro, sau 15:10 nó chốt ngày.

Phần giả định không tự động, vì đó là chỗ thầy chấm cách nghĩ của nhóm.
