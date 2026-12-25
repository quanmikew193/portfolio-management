# 9. Báo cáo

Tối đa 15.000 từ. Nhóm viết khoảng 14.300 để còn chỗ cho bảng và chú thích. Điểm nằm ở **giải thích và nhìn lại**, nên nguyên liệu phải gom trong tháng 1; tháng 2–3 chỉ còn viết.

## 9.1 Khung bài

| Phần | Từ | Viết | Đọc soát | Nguyên liệu có sẵn |
|---|---|---|---|---|
| Mở đầu: nhiệm vụ, kết quả chính trong 5 dòng | 400 | PM | Cả nhóm | Bảng điều khiển |
| 1. Trading philosophy | 2.000 | PM | Analyst | [1. Chiến lược](1-chien-luoc.md), file lọc, nhật ký quyết định |
| 2. Portfolio construction | 3.000 | Analyst | PM | Hồ sơ cố định và active, Excel tờ 4, 6, 7 |
| 3. Risk identification | 2.500 | Data 2 | Data 1 | Excel tờ 5, 10, `var-28-12.md` |
| 4. Risk appetite | 2.000 | Broker | PM | `khau-vi.csv`, biên bản họp |
| 5. CAPM và thực tế | 2.000 | Data 1 | Data 2 | Excel tờ 8, 9 |
| 6. Công cụ AI | 2.000 | Data 2, Analyst | Broker | `bang-chung/ai/` |
| Kết: ba bài học, một điều sẽ làm khác | 400 | PM | Cả nhóm | Sáu trang ghi nhớ ngày 2/2 |
| Phụ lục: danh mục và số dư, sổ lệnh, bảng lọc, đoạn chat AI | – | Data 1 | Broker | Repo |

Đề viết bằng tiếng Anh. Nếu bài phải nộp bằng tiếng Anh thì nháp thẳng bằng tiếng Anh; các tờ Excel đã có nhãn hai thứ tiếng.

## 9.2 Mỗi đoạn văn theo bốn câu

1. **Nhóm đã làm gì** (có ngày, có số).
2. **Vì sao** (một khái niệm của môn, gọi đúng tên).
3. **Kết quả** (số thật, so với kỳ vọng).
4. **Rút ra gì** (điều sẽ làm khác, hoặc điều đã được chứng minh).

*Ví dụ:* "Ngày 12/1 nhóm bán mã ABC ở 41.800, thấp hơn giá mua 7,1%. Đây là lệnh cắt theo luật đặt trước khi mua, nhằm tránh *disposition effect*. Mã này sau đó hồi 5%, nên lệnh cắt làm nhóm mất cơ hội 2,1 triệu; nhưng cùng luật đó đã tránh được khoản lỗ 14% ở mã XYZ. Tính cả hai, kỷ luật cắt lỗ giúp quỹ giữ được … triệu." *(Số chỉ để minh họa.)*

## 9.3 Mười câu báo cáo phải trả lời được

1. Nhóm là nhà đầu tư kiểu gì, và lệnh nào chứng minh điều đó?
2. Vì sao năm mã này mà không phải năm mã khác? So với rổ nào?
3. Vì sao tỷ trọng như vậy?
4. Một ngày xấu mất bao nhiêu? Con số đó thiếu điều gì?
5. Rủi ro nào đa dạng hóa được, rủi ro nào không?
6. Nhóm nói thích rủi ro, vậy có làm đúng như nói không?
7. Khẩu vị đổi vào ngày nào, vì chuyện gì?
8. CAPM kỳ vọng bao nhiêu, thực tế bao nhiêu, phần chênh do đâu?
9. AI đúng chỗ nào, sai chỗ nào, theo khung lý thuyết nào?
10. Nếu làm lại, đổi một điều gì?

## 9.4 Lịch

| Hạn | Việc |
|---|---|
| 2/2 | Mỗi người **một trang** khi còn nhớ: ba quyết định đáng nhớ nhất, một lần sai, khẩu vị đổi ra sao |
| 17/2 | Dàn ý: mỗi mục một câu kết luận, kèm tên bảng hoặc hình sẽ dùng |
| 28/2 | Nháp đầu |
| 7/3 | Soát chéo: người đọc chấm theo thang điểm, ghi **ba chỗ phải sửa**, dùng `/cham-thu` để có góc nhìn thứ ba |
| 12/3 | Sửa xong |
| 15/3 | PM ghép, sửa giọng văn cho thống nhất |
| 21/3 | Định dạng, soát trích dẫn |
| 24/3 | Đọc to cả bài, chấm và ký phiếu đánh giá chéo |
| **29/3** | Nộp. Sớm hai ngày để còn chỗ cho sự cố |
| 31/3 23:59 | Hạn của thầy. Trễ mỗi giờ mất 1 điểm |

Tết Nguyên đán là 6/2, nên không hẹn việc gì từ 3/2 tới 16/2.

## 9.5 Kiểm tra trước khi nộp

- [ ] Word không quá 15.000 từ, Excel mở được, công thức còn sống
- [ ] Danh mục ban đầu và bổ sung có danh sách mã và số dư, có ảnh chụp
- [ ] Mỗi bảng, mỗi hình có số, tên, nguồn, và được nhắc tới trong bài
- [ ] Số trong Word khớp số trong Excel (Data 2 dò từng số)
- [ ] Mỗi trích dẫn trong bài có trong danh mục và ngược lại
- [ ] Có mục khai báo dùng AI
- [ ] Không có câu nào chép từ mạng xã hội
- [ ] Phiếu đánh giá chéo đủ tên, phần việc, điểm trung bình, chữ ký
- [ ] PM nộp, chụp màn hình xác nhận, lưu `bang-chung/nop-bai/`
