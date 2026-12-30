# 3. Lọc cổ phiếu (stock screening)

Máy đi từ 400 mã xuống còn khoảng 10. Người đi từ 10 xuống còn 2. Trang này chỉ cách làm cả hai nửa.

| Bộ lọc | Dùng cho | Ai chạy | Gõ | Khi nào |
|---|---|---|---|---|
| Rổ cố định | 5 mã mua 28/12 | Linh | `/loc co-dinh` | Tối 25/12 |
| **Khung chọn mã active** ([mục 3.4](#34-khung-chọn-mã-active-dùng-cho-cả-ba-nhịp)) | Cả ba nhịp | Linh, Huy | Nhìn biểu đồ ngày | Danh sách chờ trước tối 30/12, xem biểu đồ tối 30/12, 5/1, 12/1 |
| Sóng Tết, ngược số đông | Chỉ để tham khảo từ 28/12 | | `/loc tet`, `/loc nguoc-dong` | |

Kết quả tự lưu vào `ket-qua/`, có ngày trong tên file, và là phụ lục có sẵn cho báo cáo. Chạy sau 15:30 để dùng giá đóng cửa.

## 3.1 Bốn bước, không bỏ bước nào

```mermaid
flowchart LR
  A["Cả sàn HOSE<br/>khoảng 400 mã"] -->|"thanh khoản, ngành cấm"| B["khoảng 80 mã"]
  B -->|"tiêu chí của bộ lọc"| C["10–14 mã"]
  C -->|"6 câu máy không biết"| D["4 hồ sơ"]
  D -->|"phản biện, định giá, họp"| E["2 mã<br/>hoặc tiền mặt"]
```

1. **Chạy bộ lọc.** Đọc cả cột "Cần để ý" chứ không chỉ cột "Đạt".
2. **Trả lời 6 câu máy không biết** (mục 3.5) cho khoảng 6 mã đầu bảng. Mất 5–10 phút mỗi mã với Claude.
3. **Chọn 4 mã viết hồ sơ** (ít nhất 3) bằng `/ho-so`. Ghi một câu vì sao bỏ các mã còn lại. Câu này dùng cho báo cáo.
4. **Định giá** bằng `/dinh-gia`, rồi mới viết phần A của hồ sơ.

## 3.2 Bộ lọc 1: rổ cố định

Phần này không bán được, nên tiêu chí hướng tới "chịu được một tháng xấu".

**Loại trước**
- Ngân hàng, bất động sản: 16 mã trong VN30.
- Chưa có giá từ đầu 2024: TCX, VPL. Đề yêu cầu tính VaR bằng giá từ 1/1/2024.

**Chấm 4 tiêu chí**

| Tiêu chí | Đạt khi | Vì sao |
|---|---|---|
| Rẻ hơn chính nó | P/E thấp hơn **trung vị** 3 năm (chứng khoán thì dùng P/B) | Trung vị, không phải trung bình: MSN có vài quý lãi rất mỏng nên trung bình P/E bị kéo lên hàng chục lần |
| Lãi 9 tháng không giảm | Lãi công ty mẹ 9 tháng 2026 từ bằng cùng kỳ trở lên | Rẻ mà lãi đang tụt là rẻ có lý do |
| Nợ vừa phải | Nợ vay trừ tiền mặt nhỏ hơn 1 lần vốn chủ | Lãi suất cao thì công ty nợ nhiều đau trước |
| Ít biến động | Độ lệch chuẩn 60 phiên không cao hơn mức giữa của rổ | Không cắt lỗ được thì phải chọn mã êm |

**Đọc điểm:** 4/4 xem trước. 3/4 được chọn nếu nói rõ trượt tiêu chí nào và vì sao vẫn chấp nhận. Từ 2/4 trở xuống thì loại.

**Kết quả thật, giá đóng cửa 25/12/2026** ([file đầy đủ](../ket-qua/2026-12-25-loc-co-dinh.md))

| Nhóm | Mã | Phải nói rõ điều gì nếu chọn |
|---|---|---|
| 4/4 | MWG, SAB, VNM | MWG có beta cao nhất nhóm này (1,16). SAB: thuế bia tăng từ 1/1. SAB và VNM cùng ngành |
| 4/4, có cảnh báo | HPG, MSN | HPG là hàng chu kỳ, và thép gắn với xây dựng: **câu hỏi mở cho Quân**. MSN có lãi tăng đột biến, phải tách khoản một lần |
| 3/4 | FPT, GAS, GVR, SSI, BSR | Cả năm đều trượt vì biến động mạnh. BSR và GVR còn là hàng chu kỳ |
| 2/4, loại | MCH, VJC | MCH đắt hơn chính nó. VJC có nợ ròng 2,3 lần vốn và P/E 48,7; hợp với nhịp 1 hơn |

Đây là danh sách để viết 7 hồ sơ, **chưa phải lựa chọn của nhóm**. Năm mã được chốt tối Chủ nhật 27/12.

**Ghép năm mã thành một rổ.** Điểm từng mã cao chưa đủ. Gõ `/chia-tien FPT=40tr VNM=40tr …` và nhìn bốn thứ: không quá 2 mã một ngành; tương quan từng cặp; beta rổ; tháng tệ nhất. Thử ít nhất ba rổ, giữ lại cả ba kết quả: báo cáo cần câu "nhóm đã so sánh với phương án khác".

## 3.3 Bộ lọc 2: sóng Tết

| Điều kiện | Vì sao |
|---|---|
| Thuộc danh sách đi lại, du lịch, đồ uống, thực phẩm ([data/nhom-tet.csv](../data/nhom-tet.csv)) | Chỉ hai nhóm này từng giữ được tới giữa tháng 1 |
| Khớp từ 20 tỷ mỗi phiên | Bán 50 triệu lúc nào cũng có người mua |
| 20 phiên qua khỏe hơn VN-Index | Sóng Tết chạy theo dòng tiền; mã đang yếu thì tháng này không phải lượt của nó |

Kết quả 25/12: 9 mã qua lọc, gồm PAN, NAF, VNM, VJC, SAB, SBT, BAF, HAG, VPL ([file đầy đủ](../ket-qua/2026-12-25-loc-tet.md)). MCH, HVN, MSN, DBC yếu hơn VN-Index nên không qua.

**Cột phải nhìn kỹ là "Từ giữa tháng 12".** Sóng Tết mạnh nhất rơi vào 13–28/12. Mã đã chạy nhiều trong khoảng đó thì phần còn lại càng ít.

**Nói thẳng với cả nhóm:** riêng điều kiện "khỏe hơn VN-Index" gần như không cho lợi thế. Trên 16.500 lần từ 2018, sau 10 phiên có 26% chạm +7% trước, 23% chạm −7% trước, lãi trung bình 0,3%, thấp hơn phí 0,7%. Vì vậy hồ sơ nhịp 1 **bắt buộc** có một chuyện riêng của công ty trong 31/12–15/1: đơn hàng, sản lượng bay, chốt cổ tức, kết quả tháng 12. Chỉ viết "Tết đến" thì Quân trả lại.

## 3.4 Khung chọn mã active, dùng cho cả ba nhịp

**Quân quyết tối 28/12/2026:** ba nhịp active chỉ mua khi thấy mã đang có xu hướng tăng về kỹ thuật. **Tuyệt đối không bắt đáy**, đã có FPT là mã bắt đáy rồi.

**Cập nhật 30/12/2026, ba chỗ khác bản trước:** giá **phải** đóng cửa trên MA20; thêm bước 3; ngân hàng và VIC đưa vào model để theo dõi cho nhịp 2, 3.

**Bước 1. Danh sách chờ 6 mã, Linh và Huy cùng lập**

| Điều kiện | Cụ thể |
|---|---|
| Được phép mua | Thuộc VN-Index, khớp từ 20 tỷ mỗi phiên. Hạn chế ngân hàng, bất động sản (xem bước 3) |
| Ngành còn chỗ | Thực phẩm và đồ uống đã đủ 2 mã (VNM, SAB), không chọn thêm. Bán lẻ, du lịch, công nghệ: tối đa 1 mã mỗi ngành. Ngành khác: tối đa 2 mã |
| Có lý do | Lãi quý 3 không giảm so với cùng kỳ. Không chạy theo tin tức mới. Không chọn mã để chờ báo cáo quý 4 |
| Không có tin xấu | Không sắp phát hành thêm cổ phiếu, không kế hoạch lỗ, không kiện tụng |
| Đủ liều | Ưu tiên beta cao, vì 5 mã đang giữ rất êm (beta 60 phiên gần nhất khoảng 0,4) |

**Bước 2. Tối trước ngày mua (30/12, 5/1, 12/1), mở biểu đồ ngày**

1. **Mã đang tăng, tuyệt đối không bắt đáy.** Phải đủ cả hai:
   - Giá đóng cửa trên MA20 (giá trung bình 20 phiên).
   - Chỉ ra được xu hướng tăng: MA20 dốc lên, hoặc đỉnh sau và đáy sau đều cao hơn lần trước.
2. **Không mua đuổi:** giá cách MA20 không quá 7%. Xa hơn thì giá chỉ cần lùi về MA20 là chạm điểm cắt −7%.
3. **VN-Index:** trên MA20 thì mua tối đa 2 mã, dưới MA20 thì tối đa 1 mã.
4. **Nhiều mã cùng đạt:** ưu tiên mã vừa vượt đỉnh 20 phiên với khối lượng từ 1,5 lần trung bình. Hai mã phải khác ngành.

Ví dụ giá 28/12 (VNDirect): VJC 142.200, MA20 khoảng 135.400 và dốc lên, cách 5%: đạt. HPG 17.800, MA20 khoảng 19.600 và dốc xuống: chưa đạt.

**Bước 3. Chốt ở cuộc họp**

- Chỉ chốt mã đạt hết bước 1 và bước 2: tối đa 2 mã, VN-Index dưới MA20 thì tối đa 1 mã. **Không mã nào đạt thì giữ tiền.**
- Mã chưa đạt ở lại làm dự phòng cho nhịp sau, đưa vào model để theo dõi tiếp.
- Ngân hàng và VIC không đánh ở nhịp 1, chỉ đưa vào model để theo dõi cho nhịp 2, 3. Luật trong `luat.toml` vẫn cấm mua ngân hàng (trừ CTG ở nhịp 3) và bất động sản. Họp tối 30/12 chốt giữ cấm hay đổi thành hạn chế.

**Nói thẳng với cả nhóm:** khung giúp tránh mã đang rơi, chưa tự tạo ra lãi. Claude thử nhanh ngày 28/12 trên giá VNDirect 2018–2026 (mua thứ Tư, giữ 11 phiên, cắt −7%, sau phí):
- Lãi trung bình khoảng −0,5% mỗi lệnh, ngang mua bừa. Lãi phải đến từ lý do chọn mã.
- Điều 1: lúc thị trường yếu, mã trông như đang lên mà còn dưới MA20 bị cắt 35% số lệnh, trên MA20 khoảng 20%. Vì vậy giá phải đóng cửa trên MA20 mới được mua.
- Điều 4: mã vừa vượt đỉnh kém chọn bừa trong các mã đạt một chút ở 8/9 năm.

Hưng thử lại ngày 29/12 trên giá từ 2024, ra cùng kết luận: mua mã dưới MA20 kém cả mua bừa. Ưu tiên beta cao hay mã vừa vượt đỉnh đều kém chọn đại một chút, nhưng chưa đủ chắc.

<details><summary>Bộ lọc cũ, ngược số đông: từ 28/12 chỉ để tham khảo, không dùng để chọn mã</summary>

**Điều kiện mở cửa:** VN-Index phải thấp hơn đỉnh một năm từ 15%. Hôm nay là 18,4%. Nếu chỉ số hồi lên và khoảng cách còn dưới 15% thì bộ lọc này **đóng**, vì lúc bình thường mua mã rơi mạnh chỉ thắng 45% số lần.

| Điều kiện | Vì sao |
|---|---|
| Giảm từ 20% trong 60 phiên | Đây là định nghĩa "bị bán quá tay" của nhóm |
| Khớp từ 20 tỷ mỗi phiên | Ra vào được |
| Không ngân hàng, bất động sản | Luật của Quân |

Sau đó chấm 4 tiêu chí: rẻ hơn chính nó; lãi 9 tháng không giảm; nợ vừa phải; thuộc **30 mã thanh khoản lớn nhất**. Tiêu chí cuối quan trọng: lợi thế 59% chỉ thấy ở nhóm 30 mã này, xuống hạng 101–250 thì chỉ còn 52%.

**Kết quả thật ngày 25/12** ([file đầy đủ](../ket-qua/2026-12-25-loc-nguoc-dong.md)): 405 mã → 84 đủ thanh khoản → 14 mã.

| Điểm | Mã | Ghi chú |
|---|---|---|
| 4/4 | FPT, BSR | BSR có cảnh báo hàng chu kỳ và lãi đột biến |
| 3/4 | GEX, PNJ | Trượt vì **lãi giảm**: GEX −32%, PNJ −71%. Cần lý do rất mạnh |
| 3/4 | PVT, PLX, BVH, GVR, DPM, DCM, DGW | Trượt vì không thuộc 30 mã thanh khoản lớn nhất |
| 1–2/4 | VSC, VTP, GEL | Loại |

Danh sách này sẽ đổi. Ngày 4/1 và 11/1 phải chạy lại, **không dùng lại danh sách cũ**. Bản mới nhất: [28/12](../ket-qua/2026-12-28-loc-nguoc-dong.md), 16 mã.

**Cột "5 phiên gần nhất" và "Khối ngoại" không tính điểm.** Mình đã thử: đòi giá hồi 5 phiên hoặc vượt lại đường trung bình 50 phiên rồi mới mua thì chỉ thắng 42% số lần. Nhìn để hiểu ai đang bán, không dùng để loại.

</details>

## 3.5 Sáu câu máy không biết

Mỗi mã định viết hồ sơ phải qua đủ sáu câu. `/ho-so` sẽ cùng bạn đi từng câu, có tìm web.

1. **Vì sao nó bị bán?** Viết một câu có ngày và nguồn. Không tìm được lý do thì ghi "không rõ", đừng đoán.
2. **Có kiện tụng, điều tra, gian lận, chậm công bố thông tin, kiểm toán ngoại trừ không?** Có thì loại, không bàn thêm.
3. **Có nợ hoặc trái phiếu lớn đáo hạn trong sáu tháng tới không?**
4. **Có mất khách hàng lớn, mất ưu đãi thuế, hay đổi chính sách không?**
5. **Có sắp phát hành thêm cổ phiếu không?** Phát hành làm loãng lãi trên mỗi cổ phiếu.
6. **Tháng 1 năm ngoái công ty đã công bố gì, ngày nào?** Máy lấy sẵn trong bảng số liệu. Đây là gợi ý tốt nhất cho sự kiện của tháng 1 này.

## 3.6 Bốn cái bẫy đã gặp thật

| Bẫy | Ví dụ ngày 25/12 | Tránh bằng cách |
|---|---|---|
| **P/E thấp vì lãi đang ở đỉnh** | BSR: P/E 3,3 nhưng lãi 9 tháng gấp 11 lần cùng kỳ. Lãi về mức thường thì P/E vọt lên ngay | Hàng chu kỳ xem P/B: BSR 1,1 so với mức giữa 1,3, tức chỉ rẻ hơn một chút, không phải rẻ gần ba lần như P/E cho thấy |
| **Lãi tăng vì một khoản một lần** | MSN: lãi 9 tháng +205% | Tờ 5 của file định giá: "Lãi khác trên lãi trước thuế". Trên 15% thì trừ ra rồi tính lại P/E |
| **Rẻ vì đang hỏng thật** | PNJ: P/E 3,7, giảm 51% trong 60 phiên, lãi 9 tháng −71% | P/E dùng lãi 4 quý **đã qua**. Lãi còn rơi thì P/E thật cao hơn nhiều. Tính lại bằng lãi quý gần nhất × 4 |
| **Lãi có, tiền không** | FPT: lãi 9 tháng +13%, nhưng tiền từ kinh doanh 9 tháng chỉ 952 tỷ, giảm 84% so với cùng kỳ | Tờ 5: "Tiền thu về trên mỗi đồng lãi". Dưới 0,8 thì phải giải thích: phải thu, tồn kho, hay trả trước? |

## 3.7 Nếu công cụ hỏng thì lọc bằng tay

1. Lấy danh sách VN30 và thanh khoản trên bảng giá SSI iBoard, sắp theo giá trị khớp lệnh.
2. P/E, P/B từng năm và báo cáo quý: Vietstock hoặc CafeF, mục tài chính của từng mã.
3. Giá 60 phiên: đồ thị ngày, đo từ phiên thứ 60 tính lùi.
4. Ghi vào bảng cùng các cột như trên, lưu ở `ket-qua/` với tên có ngày và chữ `bang-tay`.

## 3.8 Đưa phần này vào báo cáo

Phần triết lý (14 điểm) hỏi đúng câu "chọn cổ phiếu như thế nào". Viết theo phễu ở mục 3.1 với **số thật của nhóm**: bao nhiêu mã vào, bao nhiêu mã ra, loại vì sao. Đính kèm một bảng lọc làm phụ lục. Một ví dụ về cái bẫy đã tránh được (như BSR) đáng giá hơn một trang định nghĩa P/E.
