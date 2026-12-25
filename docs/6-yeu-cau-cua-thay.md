# 6. Từng yêu cầu của thầy, nhóm đạt bằng cách nào

100 điểm chia thành 8 dòng. Mỗi dòng dưới đây có: thầy hỏi gì, nhóm trả lời bằng gì, giữ bằng chứng nào, ai lo, và lỗi hay mất điểm. Đọc phần của mình trước khi bắt đầu, và đọc lại trước khi viết báo cáo.

## Bảng tổng

| # | Phần | Điểm | Người viết | Người đọc soát | Bằng chứng chính |
|---|---|---|---|---|---|
| 1 | Trading philosophy | 14 | PM | Analyst | [Chiến lược](1-chien-luoc.md), kết quả lọc, nhật ký quyết định |
| 2 | Portfolio construction + CAPM | 13 | Analyst | PM | 7 hồ sơ cố định, Excel tờ 4 |
| 3 | Risk identification | 13 | Data 2 | Data 1 | Excel tờ 5, 10; `var-28-12.md` |
| 4 | Risk appetite | 14 | Broker | PM | `khau-vi.csv` sáu lần chấm, biên bản họp |
| 5 | CAPM và thực tế | 13 | Data 1 | Data 2 | Excel tờ 8, 9 |
| 6 | Công cụ AI | 13 | Data 2, Analyst | Broker | `bang-chung/ai/`, ảnh chụp, phản biện |
| 7 | Trình bày | 10 | Data 1 | Cả nhóm | Word, Excel |
| 8 | Trích dẫn | 10 | Broker | Cả nhóm | `bao-cao/tai-lieu.md` |

**Điều kiện bắt buộc, thiếu là mất điểm ngay**

- [ ] Ít nhất 5 mã VN30, tạo đúng ngày 28/12, không bán cho tới hết kỳ
- [ ] VaR 99% một ngày bằng phương pháp lịch sử, giá ngày từ 1/1/2024
- [ ] Beta của danh mục ban đầu
- [ ] Bản sao danh mục ban đầu và danh mục bổ sung: danh sách mã và số dư
- [ ] Bằng chứng dùng AI: ảnh chụp hoặc nguyên văn đoạn chat, kèm phản biện
- [ ] Một file Excel và một file Word, Word không quá 15.000 từ
- [ ] Phiếu đánh giá chéo do trưởng nhóm nộp, đủ chữ ký. Thiếu: trừ cả nhóm 10–20 điểm
- [ ] Nộp trước 23:59 ngày 31/3/2027 giờ Việt Nam. Trễ mỗi giờ trừ 1 điểm

---

## 1. Trading philosophy (14 điểm) · PM

**Thầy hỏi:** chọn cổ phiếu thế nào, lấy gì để hơn thị trường, là nhà đầu tư value, growth hay pha trộn, và vì sao.

**Nhóm trả lời**
1. Tự nhận: *value theo hướng ngược số đông*. Nói luôn vì sao không trộn: lãi suất, và lý do đo lường (trộn thì không biết thắng nhờ gì).
2. Nguồn của phần hơn thị trường: ba thứ cụ thể. Mã lớn bị bán quá tay khi thị trường yếu; mua trước ngày có tin; kỷ luật cắt lỗ.
3. Phễu lọc với số thật: 405 mã còn 14 còn 4 hồ sơ còn 2.
4. **Bằng chứng ngược**: value chỉ hơn 5/11 quý; rổ Tết thua 8/10 mùa. Rồi nói nhóm đã sửa chiến lược thế nào vì những con số đó.
5. Vì sao thị trường Việt Nam cho phép cách này: nhà đầu tư cá nhân nhiều, vay ký quỹ cao, biên độ ngày.

**Bài điểm cao khác ở chỗ:** triết lý giải thích được *từng lệnh thật* của nhóm. Người đọc lấy một lệnh bất kỳ trong sổ và thấy nó đi ra từ triết lý.

**Lỗi hay gặp:** chép định nghĩa value của Buffett; nói "nhóm pha trộn" vì ngại chọn; giấu số liệu bất lợi.

## 2. Portfolio construction (13 điểm) · Analyst

**Thầy hỏi:** danh mục ban đầu gồm gì, vì sao mua từng mã. Gợi ý: cơ bản, kỹ thuật, tin tức và vĩ mô, tỷ trọng và lý do. Cộng kỳ vọng CAPM.

**Nhóm trả lời**
1. Bảng danh mục: mã, số cổ phiếu, giá khớp, giá trị, tỷ trọng, ngành, beta. Lấy từ Excel tờ 4, kèm ảnh chụp tài khoản.
2. Mỗi mã **nửa trang**: rẻ so với chính nó ra sao, lãi 9 tháng, một rủi ro lớn nhất, vai trò trong rổ.
3. Kỹ thuật: một câu mỗi mã, đang khỏe hay yếu hơn VN-Index, và nó ảnh hưởng tới lúc mua thế nào.
4. Vĩ mô: chỉ ba yếu tố, mỗi yếu tố kèm chữ "vì vậy nhóm…". Lãi suất → value. Bất động sản → không ngân hàng. Vay ký quỹ kỷ lục → chia ba nhịp.
5. **Vì sao tỷ trọng như vậy:** mã biến động mạnh cầm ít hơn; không quá 2 mã một ngành; so với hai rổ khác đã thử (kết quả `/ro` tối 27/12).
6. CAPM: ba cách chọn đầu vào, chọn cách A và nói vì sao.

**Bài điểm cao khác ở chỗ:** nói rõ mã nào đã bị loại và vì sao. Thầy dặn trong đề: phải cân bằng, chọn lọc, không nhồi vĩ mô nếu không chỉ ra nó giúp chọn mã thế nào.

**Lỗi hay gặp:** năm bài phân tích công ty rời nhau, không có đoạn nào nói về *rổ*.

## 3. Risk identification (13 điểm) · Data 2

**Thầy hỏi:** rủi ro hệ thống, rủi ro riêng, và VaR 99% một ngày bằng phương pháp lịch sử, cả tính lẫn bàn.

**Nhóm trả lời**
1. Hệ thống: beta rổ, kịch bản VN-Index giảm 5/10/15% (tờ 10), và ba nguồn đang có thật: tiền vay ký quỹ, thuế quan của Mỹ, lãi suất.
2. Riêng: tương quan từng cặp, tỷ trọng ngành, một rủi ro cụ thể mỗi mã; phần VaR giảm được nhờ ghép rổ.
3. VaR: năm bước tính, con số, vị trí trong danh sách 741 ngày, trung bình khi vượt.
4. **Mười ngày xấu nhất và nguyên nhân từng ngày** (3/4/2025, 8/4/2025, 9/3/2026…). Phần này cho thấy nhóm hiểu con số chứ không chỉ bấm hàm.
5. Giới hạn của VaR lịch sử, và kiểm tra lại: trong 23 phiên có vượt lần nào không.

**Lỗi hay gặp:** tính VaR cho cả quỹ thay vì danh mục ban đầu; quên giá điều chỉnh; dừng ở con số.

## 4. Risk appetite (14 điểm) · Broker

**Thầy hỏi:** thích hay ngại rủi ro? Ảnh hưởng thế nào tới việc chọn mã? Có thay đổi trong kỳ không?

**Nhóm trả lời**
1. Bằng chứng không ai làm giả được: **sáu lần chấm điểm riêng** (25/12, 2/1, 8/1, 15/1, 22/1, 29/1), mỗi lần có lý do. Vẽ thành một đường.
2. So lời nói với hành động: nói điểm 4 mà tỷ lệ tiền mặt là bao nhiêu? Có dời điểm cắt không? Có bỏ nhịp nào vì sợ không?
3. Chuyện thật: lần cắt lỗ đầu tiên, ai muốn giữ lại, nhóm làm gì. Lấy từ biên bản họp.
4. Khái niệm để gọi tên: *loss aversion*, *disposition effect* (bán mã lãi quá sớm, giữ mã lỗ quá lâu), *herding*. Mỗi khái niệm gắn với **một lệnh thật**.
5. Kết luận: khẩu vị đã đổi thế nào, vì sao.

**Bài điểm cao khác ở chỗ:** thừa nhận chỗ nhóm không làm đúng như mình nói.

**Lỗi hay gặp:** viết lại từ trí nhớ vào tháng 3. Vì vậy phải chấm **đúng ngày**, 2 phút mỗi lần.

## 5. CAPM kỳ vọng so với thực tế (13 điểm) · Data 1

**Thầy hỏi:** so kỳ vọng CAPM với lợi nhuận thật, bàn chênh lệch và nó nói gì về rủi ro đầu tư cổ phiếu.

**Nhóm trả lời**
1. Bảng từng mã và cả rổ: kỳ vọng, thực tế, chênh lệch (tờ 9).
2. Tách chênh lệch thành phần thị trường và phần chọn mã. Giải thích phần chọn mã bằng tin có ngày.
3. CAPM là lợi nhuận **đòi hỏi trung bình trong một năm**, không phải dự báo một tháng. Vì vậy kỳ vọng tháng dưới 1% còn thực tế có thể ±10%.
4. Vì sao CAPM dễ lệch ở Việt Nam: giả định ai cũng vay được ở lãi suất phi rủi ro, không ma sát, đo rủi ro chỉ bằng beta; beta lại đổi theo giai đoạn; Vingroup kéo chỉ số.
5. Bài học: chênh lệch tới từ đâu thì lần sau kiểm soát bằng gì.

**Lỗi hay gặp:** so kỳ vọng **năm** với thực tế **tháng**; coi thực tế thấp hơn là "CAPM sai" rồi dừng.

## 6. Công cụ AI (13 điểm) · Data 2 và Analyst

**Thầy hỏi:** dùng một công cụ AI phân tích và khuyến nghị (mua/bán) **một khía cạnh** của một mã đưa vào active; phản biện lại; đánh giá ưu và nhược bằng **một khung lý thuyết của môn, nêu tên khung**.

**Nhóm trả lời**
1. Chọn mã đứng đầu nhịp 1 ngay ngày 29/12. Nhóm không mua mã đó thì làm lại với mã đứng đầu nhịp 2.
2. Hỏi đúng một khía cạnh, ví dụ: tỷ giá ảnh hưởng thế nào tới lãi quý 4 của mã này?
3. Kiểm chứng **ít nhất hai con số** AI đưa ra, ghi đúng hay sai và nguồn gốc.
4. Phản biện: AI bỏ sót gì về thị trường Việt Nam? Nó có đồng ý với mình quá dễ không? Hỏi lại theo hướng ngược xem nó có đổi ý không.
5. Chấm bằng khung: *foreign exchange risk*, *interest rate risk* hoặc *business risk*. Mỗi khung gồm: mã này chịu rủi ro đó qua kênh nào, AI nói gì, đúng tới đâu.
6. Kết cục: nhóm làm theo hay làm ngược AI, và sau đó giá đi thế nào.

**Công cụ:** đề nêu Toggle AI, [Tickeron](https://tickeron.com), [Scanz](https://scanz.com/) "hoặc công cụ khác". Tickeron và Scanz chủ yếu cho cổ phiếu Mỹ; Toggle nay là [Reflexivity](https://reflexivity.com/en). Nhóm dùng Claude, và nên thử thêm một công cụ thứ hai để so sánh.

**Lỗi hay gặp:** chỉ dán ảnh chụp; khen AI chung chung; không nêu tên khung lý thuyết.

## 7. Trình bày (10 điểm) · Data 1

Một phong cách bảng, một phong cách biểu đồ, số có đơn vị và ngày. Mục lục, đánh số bảng và hình, mỗi hình có một câu "hình này cho thấy…". Excel: mỗi tờ có tên, có nguồn, công thức sống. Đọc to cả bài một lần ngày 24/3.

## 8. Trích dẫn (10 điểm) · Broker

- Ghi nguồn **ngay khi dùng** vào `bao-cao/tai-lieu.md`: tác giả, ngày, tên bài, link, ngày truy cập, dùng ở phần nào.
- Hỏi thầy kiểu trích dẫn ngay tối nay. Chưa có trả lời thì dùng APA 7.
- Phải có cả sách của môn và bài nghiên cứu, không chỉ báo mạng. Ví dụ dùng được ngay: [nghiên cứu hiệu ứng Tết trên VN30 giai đoạn 2012–2024](https://www.mdpi.com/1911-8074/18/8/448).
- Dùng AI ở đâu thì khai ở đó, theo cách thầy yêu cầu.
- **Ý lấy từ mạng xã hội phải viết lại bằng lời và số liệu của nhóm.** Riêng lập luận về ngân hàng và bất động sản đang được chia sẻ rộng, nên phải viết từ số nợ xấu nhóm tự lấy, không chép câu chữ có sẵn.

---

## Đánh giá chéo: điểm của mỗi người

Mỗi người chấm bốn người còn lại (và tự chấm) theo thang 100. **Điểm cá nhân = điểm nhóm × mức đóng góp trung bình.** Nhóm được 90, đóng góp 80% thì người đó được 72.

Để không ai bất ngờ ngày 24/3: PM ghi bảng đóng góp mỗi thứ Sáu (`data/dong-gop.csv`), ai cũng xem được, và sai thì nói ngay trong tuần. GitHub tự lưu ai làm gì, lúc nào.

Đơn khiếu nại đóng góp (Group Work Contribution Statement) chỉ dùng khi có tranh chấp, cần ít nhất 2/3 thành viên ký và nộp **trước** khi nộp bài. Mục tiêu là không bao giờ phải dùng.
