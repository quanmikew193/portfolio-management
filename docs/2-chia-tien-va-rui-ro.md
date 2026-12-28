# 2. Chia tiền và kiểm soát rủi ro

Mọi con số ở đây nằm trong [luat.toml](../luat.toml). Code, Excel và Claude cùng đọc file đó, nên không ai phải nhớ, và không ai tự đổi được một mình.

## 2.1 Chia 500 triệu

| Phần | Số tiền | Số mã | Mỗi mã | Tỷ trọng |
|---|---|---|---|---|
| Cố định | 200 triệu, gồm phí | 5 | 15 tới 60 triệu | 40% |
| Active nhịp 1 | 100 triệu | 2 | 50 triệu | 20% |
| Active nhịp 2 | 100 triệu | 2 | 50 triệu | 20% |
| Active nhịp 3 | 100 triệu | 2 | 50 triệu | 20% |

**Vì sao 200/300 mà không phải 300/200?**
1. Phần cố định không cắt lỗ được. Bỏ nhiều tiền vào đó thì trần lỗ 50 triệu chỉ còn trên giấy.
2. Mục tiêu lãi nằm ở phần active, và khẩu vị rủi ro cao của nhóm phải thể hiện ở đó.
3. Nhưng không thể nhỏ hơn nữa: phần lớn 40 điểm lý thuyết của đề (chọn mã, kỳ vọng CAPM, beta, VaR) xoay quanh phần cố định. Năm mã, trung bình khoảng 40 triệu một mã, là đủ để nói chuyện tỷ trọng.

**Vì sao mỗi mã cố định từ 15 tới 60 triệu?** Kế hoạch đầu là 25 tới 50 triệu: ít hơn thì mã đó gần như không ảnh hưởng tới kết quả, nhiều hơn (25% rổ) thì một công ty quyết định cả rổ. Họp tối 27/12 nhóm chốt VNM 30%, SAB 30%, VJC 20%, FPT 10%, MWG 10%, nên Quân nới khung cho khớp. 30% của 200 triệu là 60 triệu; 10% là 20 triệu, mua theo lô 100 cổ phiếu thì còn khoảng 19 triệu.
- **Chỗ có số liệu ủng hộ:** **mã biến động mạnh hơn thì cầm ít hơn**. Từ đầu 2024, VNM và SAB dao động khoảng 1,5% mỗi ngày, FPT 1,9%, MWG 2,0% (độ lệch chuẩn, VNDirect tới 25/12/2026). VJC cũng 2,0% mà cầm gấp đôi FPT và MWG. Lý do của Quân: rổ cần một mã đang khỏe để cân với bốn mã kia. Số liệu ủng hộ: trong 250 phiên tới 28/12/2026 có 20 phiên bốn mã kia cùng rổ giảm từ 1,5%, trung bình −2,5%, còn VJC trung bình −0,5% (VNDirect). VJC vẫn giảm trong đa số các phiên đó, nên gọi là đa dạng hóa, không phải hedging.
- **Cái giá:** VNM và SAB cùng ngành thực phẩm và đồ uống, cộng lại khoảng 58% rổ. FPT hay MWG tăng 10% thì cả quỹ chỉ thêm khoảng 0,4%.

**Vì sao ba nhịp?** Vì không ai biết đáy. Thử trên 12 lần VN-Index ở đáy một năm và thấp hơn đỉnh từ 15%: chia nhịp cho lãi trung bình tương đương mua một lần, nhưng lần tệ nhất chỉ −6,0% so với −10,2%.

**Vì sao mỗi nhịp hai mã?** Một mã thì sống chết theo một tin. Ba mã trở lên thì năm người không viết và phản biện kỹ được trong ba tối.

## 2.2 Ngân sách lỗ: 50 triệu được tiêu thế nào

```mermaid
flowchart LR
  A["Trần lỗ<br/>50 triệu"] --> B["6 mã active<br/>cùng bị cắt<br/>27 triệu"]
  A --> C["Còn lại cho<br/>phần cố định<br/>23 triệu = −11,5%"]
  D["Cả quỹ lỗ<br/>30 triệu"] --> E["Cầu dao:<br/>bán hết active"]
  E --> F["Cố định phải rơi<br/>thêm 10% nữa<br/>mới chạm 50 triệu"]
```

| Tính trên | Mỗi mã active | 6 mã | Phần cố định còn được giảm |
|---|---|---|---|
| Giấy: cắt đúng −7% | 3,5 triệu | 21 triệu | 29 triệu (14,5%) |
| Thực tế: trượt giá, trung bình −9% | 4,5 triệu | 27 triệu | **23 triệu (11,5%)** |

Nhóm dùng dòng dưới. Lý do: đo trên 33.467 lần một mã HOSE chạm −7%, giá bán được trung bình là −9,0%, và 5% số lần tệ nhất là −12,5%.

## 2.3 Năm lớp phòng thủ

| Lớp | Chặn cái gì | Luật | Ai canh |
|---|---|---|---|
| 1. Trước khi mua | Mã xấu | Không ngân hàng, bất động sản; đủ hồ sơ 8 mục; có người phản biện | Linh, Huy |
| 2. Khi mua | Dồn quá nhiều vào một chỗ | 50 triệu mỗi mã; tối đa 2 mã mỗi ngành; cảnh báo khi tương quan 60 phiên trên 0,70 | Hưng |
| 3. Từng mã | Lỗ to dần vì tiếc | Cắt ở −7% so với giá mua | Phương báo, Quân bán |
| 4. Cả quỹ | Nhiều mã sai cùng lúc | Lỗ 30 triệu: bán hết active, ngừng mua, họp trong 24 giờ | Phương báo, Quân ra lệnh |
| 5. Thời gian | Giữ mã chết | Nhịp 1 bán muộn nhất 15/1; tất cả active bán hết 28/1 | Quân |

## 2.4 Vì sao cắt ở −7%

- **Chặt hơn (−5%)** thì bị nhiễu hất ra. Một mã biến động 2% mỗi ngày, sau 10 phiên lệch khoảng 6% là chuyện bình thường.
- **Lỏng hơn (−10%)** thì 6 mã cùng cắt mất khoảng 36 triệu tính cả trượt giá, vượt mốc dừng 30 triệu.
- **Có cắt so với không cắt:** 5% kịch bản xấu nhất của một mã bị bán quá tay nhẹ đi từ −19,5% còn −11,2%. Trong các giai đoạn thị trường yếu, số lần cả quỹ có lúc lỗ quá 10% giảm từ 9,9% còn 1,5%.
- **Cái giá:** khoảng 38% số mã chạm −7% trong một tháng, có mã bị cắt rồi mới hồi. Đó là phí bảo hiểm, không phải sai lầm. Trong báo cáo, liệt kê đủ các lần này.

## 2.5 Thủ tục cắt lỗ, theo phút

| Giờ | Ai | Làm gì |
|---|---|---|
| 14:15 | Phương | Gõ `/rui-ro`, dán tin RỦI RO vào nhóm. Có chữ **CẮT** thì gắn tên Quân và gọi điện |
| 14:20 | Quân | Trả lời "đã nhận" trong 5 phút |
| 14:20–14:45 | Quân | Bán hết. Muốn chắc khớp thì đặt giá sàn; phiên đóng cửa bắt đầu 14:30 |
| 14:20 quá 5 phút không trả lời | Hưng | Đặt lệnh thay Quân |
| 14:50 | Quân | Dán tin KHỚP, ghi lệnh bằng `/lenh`, chụp màn hình |
| 20:00 | Quân | Ghi một dòng vào nhật ký quyết định: cắt mã gì, vì sao sai |

**Máy báo "GIÁ CŨ"?** Nghĩa là không lấy được giá của phiên hôm nay. Phương mở bảng điện, đọc giá các mã đó và chạy lại. Không bao giờ hiểu "không lấy được giá" thành "không phải làm gì".

Không ai được họp lại để xem có nên cắt không. Muốn đổi luật thì đổi ở cuộc họp gần nhất, cho các lệnh **sau** đó.

**Các tình huống khó**
- **Chưa bán được** (mới mua, chưa đủ ngày): ghi "chờ cắt", bán ngay phiên đầu tiên được phép. Nhịp 2 và 3 mua thứ Tư nên chiều thứ Sáu đã bán được, không kẹt qua cuối tuần. Nhịp 1 mua 31/12, do nghỉ 1/1 nên chiều thứ Ba 5/1 mới bán được.
- **Nằm sàn, không ai mua:** đặt sẵn lệnh giá sàn từ đầu phiên sau, mỗi phiên một lần cho tới khi khớp.
- **Rơi qua −7% rồi hồi lên trên trước 14:15:** không cắt. Nhóm chỉ xét một lần mỗi ngày để không bị nhiễu trong phiên.
- **Tin xấu làm sai luận điểm (mục A7) khi giá mới −3%:** vẫn bán. Điểm cắt là mức tối đa, không phải điều kiện bắt buộc phải chờ.

## 2.6 Cầu dao −30 triệu

Khi cả quỹ (cố định + active + tiền mặt) còn từ 470 triệu trở xuống lúc 14:15:
1. Phương đăng **DỪNG**. Quân xác nhận bằng một chữ.
2. Quân bán toàn bộ active ngay trong phiên.
3. Các nhịp chưa mua bị hủy. Chỉ mở lại khi cả nhóm họp và Quân ghi lý do bằng văn bản.
4. Họp 30 phút trong 24 giờ. Chỉ bàn ba câu: sai ở chọn mã, ở thời điểm, hay ở thị trường? Còn nhịp nào đáng đánh? Ghi gì vào phần khẩu vị rủi ro?

Sau khi chạm mốc dừng, phần cố định phải rơi thêm khoảng 10% nữa thì quỹ mới chạm trần 50 triệu.

## 2.7 Bốn điều cấm

1. **Không mua thêm để hạ giá vốn.** Mã sai thì càng mua càng to.
2. **Không mua lại mã đã cắt** trong kỳ này.
3. **Không dời điểm cắt xuống.** Dời lên để giữ lãi thì được, ghi lại lý do.
4. **Không dùng tiền từ mã vừa cắt để mua mã khác ngoài lịch.** Tiền đó nằm im tới nhịp sau hoặc hết kỳ.

## 2.8 Phần cố định không cắt được thì kiểm soát bằng gì

Bằng cách **chọn**, vì sau 28/12 không còn làm gì được nữa:

| Công cụ | Dùng để | Xem ở đâu |
|---|---|---|
| Beta rổ | Rổ nhạy với thị trường tới đâu. Nhóm muốn dưới 1, vì phần liều đã ở active | `/chia-tien`, Excel tờ 4 |
| VaR 99% một ngày | Một ngày xấu mất bao nhiêu | `/chia-tien`, Excel tờ 5 |
| Tương quan từng cặp | Năm mã có thật là năm mã không, hay chỉ là một cược viết năm lần | `/chia-tien` |
| Tháng tệ nhất từ 2024 | Rổ từng mất bao nhiêu trong 21 phiên; so với mức 11,5% cho phép | `/chia-tien` |
| Kịch bản VN-Index giảm | Chỉ số giảm bao nhiêu thì vỡ trần 50 triệu | Excel tờ 10 |

Nếu tháng tệ nhất của rổ vượt 11,5% (gần như chắc chắn, vì đầu tháng 4/2025 cả thị trường rơi mạnh), nhóm phải **nói ra** trong báo cáo: trong một cú sập như vậy, trần 50 triệu sẽ vỡ, và đây là rủi ro hệ thống mà đa dạng hóa không xóa được.

## 2.9 Hai loại rủi ro, gọi đúng tên

| | Rủi ro hệ thống (systematic) | Rủi ro riêng (unsystematic) |
|---|---|---|
| Là gì | Cả thị trường cùng chịu: lãi suất, tỷ giá, thuế quan, dòng vốn ngoại, tiền vay ký quỹ | Riêng công ty hoặc ngành: thuế bia, giá khí, mất khách hàng, kiện tụng |
| Đo bằng | Beta; phần rủi ro còn lại sau đa dạng hóa | Tương quan, tỷ trọng ngành; phần VaR giảm được nhờ ghép rổ |
| Giảm bằng | Bớt tiền trong thị trường, chọn beta thấp, chia nhịp, mốc dừng | Thêm mã khác ngành, giới hạn 2 mã mỗi ngành, điểm cắt |
| Hiện nay đáng lo nhất | [Dư nợ ký quỹ kỷ lục 457.500 tỷ](https://tapchikinhtetaichinh.vn/du-no-margin-lap-dinh-457-500-ty-dong-du-thanh-khoan-sut-64-170710.html): giá giảm thì bị ép bán hàng loạt | Tùy mã, nằm ở mục B4 của từng hồ sơ |

## 2.10 Muốn đổi một con số trong luật

Nêu ở cuộc họp gần nhất, có lý do và số liệu. Quân chốt, sửa `luat.toml`, ghi vào `data/quyet-dinh.csv`. Không ai đổi luật trong phiên, và không đổi cho mã đang lỗ. Mỗi lần đổi là một đoạn cho phần khẩu vị rủi ro (14 điểm).
