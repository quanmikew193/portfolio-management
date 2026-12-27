# 4. Build model định giá một mã

`/dinh-gia FPT 2` dựng sẵn file Excel 5 tờ, điền 12 quý số liệu thật và mọi công thức. Việc của Linh là **thay các ô vàng bằng phán đoán của mình và viết lý do**. Trang này chỉ cách nghĩ ở từng tờ.

Hai câu hỏi khác nhau, đừng trộn:
- **Có đáng mua không?** Tờ 3 trả lời, bằng giá trị.
- **Có kịp lời trong 2–3 tuần không?** Tờ 4 trả lời, bằng sự kiện và xác suất.

Một mã đáng giá gấp đôi vẫn có thể nằm im cả tháng.

## 4.1 Tờ 1: Số liệu

12 quý: doanh thu, lãi gộp, lãi trước thuế, lãi khác, lãi công ty mẹ, ngày ra báo cáo. Máy tính biên lãi và tăng trưởng so cùng kỳ.

Trả lời một câu trước khi đi tiếp: **lãi tăng nhờ đâu?**

| Nguồn | Nhìn ở | Dùng cho quý 4? |
|---|---|---|
| Bán được nhiều hơn | Doanh thu so cùng kỳ | Có |
| Mỗi đồng doanh thu lời hơn | Biên lãi gộp | Có, nếu biết vì sao biên tăng |
| Một khoản một lần: bán tài sản, hoàn nhập dự phòng, lãi tỷ giá | Cột lãi khác | **Không.** Trừ ra trước khi dự báo |

## 4.2 Tờ 2: Dự báo lãi quý 4

Đây là phần quan trọng nhất, vì quý 4 là thứ duy nhất chưa ai biết.

| Cách | Công thức | Tin khi |
|---|---|---|
| 1. Giữ đà tăng | Lãi quý 4 năm trước × (1 + tăng trưởng 9 tháng) | Ba quý tăng đều nhau |
| 2. Mùa vụ | Lãi 9 tháng × tỷ lệ quý 4 trên 9 tháng, trung bình 2 năm | Ngành có mùa rõ: bia, bán lẻ, hàng không |
| 3. Doanh thu × biên | Doanh thu quý 4 năm trước × (1 + tăng trưởng 2 quý gần nhất) × biên lãi 2 quý gần nhất | Vừa có thay đổi lớn về giá bán hoặc chi phí |
| 4. Công ty chứng khoán | Số trong báo cáo phân tích, ghi tên và ngày | Báo cáo ra trong 60 ngày gần đây |

Các cách lệch nhau **trên 30%** nghĩa là quý 4 khó đoán. Khi đó hạ mức tin, giảm giá trị hợp lý, hoặc bỏ mã.

**Ba kịch bản.** Máy đặt sẵn 0,85 / 1,00 / 1,15. Phải sửa theo công ty và viết lý do:
- *Xấu:* điều gì khiến quý 4 thấp hơn? Ghi tên điều đó, ví dụ "giá dầu tháng 12 giảm, tồn kho giá cao".
- *Tốt:* điều gì khiến quý 4 cao hơn, và **khi nào thị trường biết**?

## 4.3 Tờ 3: Giá trị hợp lý

**Giá trị = EPS bốn quý × P/E.** EPS lấy lãi 9 tháng thật cộng quý 4 dự báo, chia số cổ phiếu.

P/E nào?

| Kịch bản | P/E dùng | Lý do |
|---|---|---|
| Xấu | Số nhỏ hơn giữa P/E hôm nay và mức thấp 25% của 3 năm | Thị trường không trả cao hơn hôm nay |
| Cơ sở | P/E giữa 3 năm × (1 − chiết khấu), mặc định chiết khấu 25% | Lãi suất cao và thị trường yếu, chưa trả lại mức cũ |
| Tốt | P/E giữa 3 năm | Tâm lý về bình thường |

**Ba phép kiểm tra chéo**
1. **P/B giữa 3 năm × giá trị sổ sách.** Với dầu khí, thép, hóa chất, chứng khoán: tin dòng này hơn P/E.
2. **P/E lý thuyết** = tỷ lệ chia cổ tức × (1 + g) ÷ (r − g), trong đó r lấy từ CAPM. Cho thấy bằng công thức vì sao lãi suất tăng thì P/E đáng trả giảm. Rất hợp để đưa vào phần triết lý.
3. **Bảng độ nhạy** P/E × lãi quý 4. Đếm ô đỏ. Quá nửa bảng là đỏ thì biên an toàn mỏng.

## 4.4 Tờ 4: Kế hoạch lệnh

| Ô | Điền thế nào |
|---|---|
| Giá mua cao nhất | Giá mà trên đó phép tính không còn đáng. Vượt thì không đuổi |
| Điểm cắt | Máy tính, −7% |
| Giá bán | Mức từng bị bán xuống gần nhất, hoặc +10%, lấy số thấp hơn. Không vượt giá trị cơ sở. Cần từ +7% |
| Xác suất chạm giá bán trước | Bắt đầu từ **tỷ lệ trong quá khứ** (máy tra sẵn), rồi mới cộng trừ theo điều riêng của mã. Lệch quá 15 điểm % phải có bằng chứng mạnh |
| Lãi kỳ vọng sau phí | Máy tính. Âm thì không mang ra họp |

**Tỷ lệ trong quá khứ** (HOSE, từ 2018, mua ở giá đóng cửa):

| Tình huống | Sau | Chạm +7% trước | Chạm −7% trước | Chạm +10% trước | Chạm −7% trước |
|---|---|---|---|---|---|
| Nhịp 1: khỏe hơn VN-Index 20 phiên | 10 phiên | 26% | 23% | 15% | 23% |
| Nhịp 2, 3: thị trường yếu, mã giảm từ 20% | 10 phiên | 47% | 31% | 34% | 33% |
| Nhịp 2, 3: như trên | 15 phiên | 54% | 35% | 42% | 39% |

Đọc bảng này kỹ: lợi thế có thật nhưng **mỏng**, và phí mua cộng phí bán ăn mất 0,7 điểm %. Nhóm chỉ thắng nếu chọn mã tốt hơn mức trung bình.

**Tính tay một lần cho hiểu.** Mua 47.100, bán 51.810 (+10%), cắt −7% (thực mất khoảng 9%), giữ 15 phiên, xác suất như quá khứ:

> 42% × 10% − 39% × 9% + 19% × 0% − 0,7% = **−0,01%**

Bằng không: chọn mã chỉ ở mức trung bình thì không có lãi. Vậy câu duy nhất đáng hỏi người viết hồ sơ là: *điều gì ở mã này làm con số 42% của bạn cao hơn quá khứ?*

## 4.5 Tờ 5: Lãi có thật không

| Kiểm tra | Báo động khi |
|---|---|
| Tiền thu về trên mỗi đồng lãi | Dưới 0,8 nhiều quý liền |
| Phải thu tăng so với doanh thu | Phải thu tăng nhanh hơn doanh thu |
| Tồn kho tăng so với doanh thu | Tăng nhanh hơn, mà không phải mùa tích trữ |
| Lãi khác trên lãi trước thuế | Trên 15% |
| Nợ vay trừ tiền mặt trên vốn chủ | Trên 1 |

Đây là tờ người phản biện mở đầu tiên.

## 4.6 Ví dụ để học: máy nói gì về FPT, và vì sao chưa được tin

*(Để học cách đọc model, không phải đề xuất mua.)* [File mặc định ngày 25/12](../mau/vi-du-dinh-gia-FPT.xlsx) cho ra: lãi quý 4 khoảng 2.947 tỷ, ba cách lệch nhau 11%, giá trị cơ sở 87.700 đồng so với giá 47.100, tức **+86%**.

Con số đẹp như vậy thì phải nghi. Bốn câu Linh phải trả lời trước khi mang ra họp:

1. **P/E giữa 3 năm là 20,6 có còn đúng không?** Ba năm đó thị trường trả giá cao cho câu chuyện AI. Nếu nhà đầu tư giờ sợ AI lấy mất việc gia công phần mềm thì mức cũ có thể không quay lại. Thử chiết khấu 40% thay vì 25%.
2. **Doanh thu quý 3 giảm 20% mà lãi tăng 12%. Vì sao?** Tách công ty con? Đổi cách ghi nhận? Chưa trả lời được thì cách 3 không dùng được.
3. **Tiền từ kinh doanh 9 tháng chỉ bằng 0,12 đồng trên mỗi đồng lãi.** Năm trước là khoảng 0,88. Tiền đi đâu?
4. **Vì sao thị trường chưa trả 87.700?** Nếu câu trả lời là "họ sai", phải chỉ ra họ sẽ nhận ra mình sai **vào ngày nào**.

Đi hết bốn câu, giá trị cơ sở có thể còn 65.000 hoặc 75.000. Con số đó mới là của nhóm.

## 4.7 Năm điều kiện để mang một mã ra họp

Tờ 4 tự chấm: (1) lãi kỳ vọng sau phí dương; (2) giá bán cao hơn giá mua ít nhất 7%; (3) giá trị cơ sở cao hơn giá bán; (4) kịch bản xấu không thấp hơn điểm cắt; (5) các cách dự báo lệch dưới 30%.

Trượt một điều chưa phải là loại, nhưng **người viết phải tự nói ra trước**, không đợi người phản biện tìm thấy.

## 4.8 Với mã cố định thì khác gì

Gõ `/dinh-gia VNM 0`. File không có tờ kế hoạch lệnh, vì phần cố định không được bán và không có điểm cắt. Thay câu "kịp lời không" bằng câu: **"Nếu nó giảm 15% trong tháng này, mình có còn đứng sau lý do đã chọn nó không?"**
