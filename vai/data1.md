# Hưng · Data 1: kết quả

**Việc chính:** làm **model danh mục**: quỹ đang lãi hay lỗ bao nhiêu, vì mã nào, hơn hay thua VN-Index. File Excel nộp thầy là của bạn.

**Bạn và Phương giúp nhau:** bạn đưa số tiền từng mã cho Phương tính rủi ro. Phương tính lại một lần để bắt lỗi giúp bạn. Ai bận thì người kia chạy thay.

## Việc của bạn

| Khi | Việc | Gõ |
|---|---|---|
| Thứ Bảy 26/12, 12:00 | So giá 12 mã trong repo với bảng giá, ghi `ket-qua/kiem-tra-gia.md` | `/data1` |
| Chủ nhật 27/12, 16:00 | Mục C của 7 hồ sơ cố định | `/data1` |
| Mỗi phiên 15:30 | Chốt ngày, dán tin KẾT QUẢ | `/chot-ngay` |
| Thứ Ba 29/12, 20:00; 5/1 và 12/1, 18:00 | Mục C của hồ sơ active: số và **một câu nhận xét** | `/data1` |
| Thứ Tư 30/12, 20:00 | Khóa Rf và phần bù rủi ro, Quân duyệt | `/data1` |
| Thứ Sáu 17:00 | Đối chiếu sổ lệnh với tài khoản game | `/data1` |
| 29–31/1 | Khóa Excel | `/data1` |

## Mục C: Claude tính, bạn nhận xét

Máy in ra: số tiền, tiền mặt còn lại, tỷ trọng ngành, beta cả quỹ trước và sau, mã nào đi cùng chiều nhất. Việc của bạn là viết **một câu** mà bảng không nói:

- Yếu: "Beta tăng từ 0,40 lên 0,49."
- Đạt: "Mua PVT thì quỹ có 3 mã chạy theo giá dầu (GAS, BSR, PVT). Trên giấy là ba ngành, thật ra là một cược."

## Cách nghĩ

1. **Nhìn cả quỹ, không nhìn một mã.** Mã tốt đặt cạnh bốn mã giống nó thì không còn tốt.
2. **Số nào cũng phải tính lại được từ đầu.** Người khác hỏi "ở đâu ra", bạn mở đúng ô.
3. **Lệch 1 đồng cũng tìm.** Lệch nhỏ thường là dấu hiệu của một lỗi lớn: quên phí, quên cổ tức, ghi nhầm mã.
4. **Giải thích lãi lỗ hằng tuần**, đừng để dồn tới tháng 3. Mỗi thứ Sáu viết hai dòng: tuần này lãi lỗ do thị trường bao nhiêu, do chọn mã bao nhiêu, vì tin gì.

## Đối chiếu thứ Sáu: 10 phút

1. Mở tài khoản game: số cổ phiếu từng mã, tiền mặt, tổng tài sản.
2. So với `BANG-DIEU-KHIEN.md`.
3. Lệch thì số của game thắng. Tìm nguyên nhân, sửa `data/lenh.csv`, ghi vào `ket-qua/doi-chieu-tuan-N.md`.

## Bẫy của vai này

- Gõ đè số vào Excel cho khớp. Công thức mất, và không ai biết. Sửa ở `data/`, rồi dựng lại.
- Dùng giá chưa điều chỉnh ngày chia cổ tức (SAB ngay ngày 28/12).
- Tin máy tuyệt đối. Mỗi tuần tự tính tay một con số bất kỳ.

## Báo cáo của bạn

Phần 5 CAPM và thực tế (13 điểm), trình bày Word và Excel (10 điểm). Đọc soát phần 3.
