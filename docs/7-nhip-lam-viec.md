# 7. Nhịp làm việc

Linh và Huy chọn cổ phiếu. Hưng và Phương làm hai model. Quân theo dõi chung và đặt lệnh. Claude làm phần nặng, mỗi người tự quyết và tự chịu trách nhiệm phần của mình.

## 7.1 Ai làm gì

| Ai | Việc chính | Claude làm | Bạn làm |
|---|---|---|---|
| **Quân** · PM | Theo dõi mọi người, hỗ trợ chiến lược, chốt mua hay không, đặt lệnh | Tóm tắt hồ sơ, soát 8 mục, chuẩn bị câu hỏi khó, ghi biên bản, kiểm tra lệnh và ghi sổ | Hỏi, nghe, quyết, giữ luật, canh giá, đặt lệnh |
| **Linh** · Analyst | Tìm cổ phiếu theo chiến lược, viết lý do | Lọc, gom số liệu, dựng model, tìm tin có nguồn | Chọn giả định, dự báo quý 4, viết luận điểm |
| **Huy** · Analyst & Broker | Kiểm tra lại mã Linh tìm, tìm mã nhịp 1 | Kéo khối ngoại, tự doanh, thanh khoản; đóng vai phe ngược lại | Đọc tâm lý, phản biện, soát lệnh trước khi Quân đặt |
| **Hưng** · Data 1, kết quả | Model danh mục: quỹ đang lãi hay lỗ, vì mã nào | Tính tỷ trọng, beta, dựng Excel, chốt ngày | Kiểm số, đối chiếu tài khoản, giải thích lãi lỗ |
| **Phương** · Data 2, rủi ro | Model rủi ro: nếu sai thì mất bao nhiêu, mã nào phải cắt | VaR, tương quan, kiểm tra điểm cắt | Báo mã phải cắt, tính lại số của Hưng, bắt lỗi AI |

**Hưng và Phương giúp nhau:** Hưng đưa số cho Phương tính rủi ro, Phương tính lại để bắt lỗi giúp Hưng. Ai bận thì người kia chạy thay, nhưng số nào cũng phải có hai người xem. Trang riêng của từng người nằm trong thư mục `.claude/skills/`.

**Ai viết, ai phản biện**

| | Viết hồ sơ | Phản biện | Vì sao |
|---|---|---|---|
| Cố định, nhịp 2, nhịp 3 | Linh | Huy | Chuyện giá trị cần người biết định giá |
| Nhịp 1 | Huy | Linh | Nhịp ngắn, chạy theo dòng tiền, Huy nhìn rõ hơn |

## 7.2 Một mã đi từ ý tưởng tới lệnh mua

```mermaid
flowchart LR
  A["Lọc<br/>/loc"] --> B["Hồ sơ A<br/>/ho-so"]
  B --> C["Quân soát 8 mục<br/>/pm"]
  C -->|thiếu| B
  C --> D["Phản biện B<br/>/phan-bien"]
  C --> E["Số liệu C<br/>/data1 /data2"]
  D --> F{"Họp chốt<br/>/hop"}
  E --> F
  F -->|mua| G["Lệnh sáng hôm sau<br/>/lenh"]
  F -->|bỏ| H["Tiền mặt<br/>và ghi lý do"]
  G --> I["Canh mỗi ngày<br/>/rui-ro"]
```

Cả hành trình nằm trong **một file**: `ho-so/nhip-2/FPT.md`. Mục A của người viết, B của người phản biện, C của Hưng và Phương, D của Quân. Mở một file là thấy hết.

## 7.3 Nhịp tuần (nhịp 1, 2, 3)

| Khi | Ai | Việc | Xong khi |
|---|---|---|---|
| Thứ Hai, sau 15:30 | Người viết | Chạy bộ lọc, trả lời 6 câu máy không biết | Chọn được 4 mã, tối thiểu 3 |
| Thứ Hai 20:00 | Người viết | Nộp mục A của 4 hồ sơ | Không còn chữ CHƯA ĐIỀN ở mục A |
| Thứ Hai 21:00 | Quân | Soát 8 mục, trả bài thiếu | Người viết sửa trước 12:00 thứ Ba |
| Thứ Ba 18:00 | Người phản biện | Nộp mục B | Có một lý do KHÔNG mua đủ mạnh |
| Thứ Ba 18:00 | Hưng, Phương | Nộp mục C | Có số và **một câu nhận xét** của mỗi người |
| **Thứ Ba 20:30** | Cả nhóm | Họp 45 phút, chốt 2 mã | Quân đọc lại lệnh, Huy soát |
| Thứ Ba 21:30 | Quân | Biên bản, nhật ký quyết định | Đẩy lên repo |
| Thứ Tư 9:15–14:30 | Quân | Mua, chụp màn hình, ghi lệnh | Tin KHỚP trong nhóm |
| Thứ Tư 15:30 | Phương | Kiểm tra điểm cắt đã vào bảng theo dõi | |
| Thứ Sáu 17:00 | Hưng | Đối chiếu sổ lệnh với tài khoản game | Lệch 0 đồng, hoặc biết vì sao lệch |
| Thứ Sáu 18:00 | Cả nhóm | Chấm khẩu vị rủi ro, 2 phút, chấm riêng | `/khau-vi` |
| Thứ Sáu 20:00 | Quân | Cập nhật bảng đóng góp | Ai cũng xem được |

**Nhịp 1 lùi một ngày:** phản biện và số liệu nộp 20:00 thứ Ba 29/12, họp thứ Tư 30/12, mua thứ Năm 31/12. Hai buổi họp sau nhịp 3 vẫn vào thứ Tư: 20/1 và 27/1.

Tuần đầu nghỉ thứ Sáu 1/1 nên ba việc của thứ Sáu dời sang thứ Bảy 2/1.

## 7.4 Nhịp ngày (các phiên từ 28/12 tới 28/1)

| Giờ | Ai | Việc | Mất |
|---|---|---|---|
| 8:45 | Huy | Tin sáng: mỗi mã đang giữ một dòng, sự kiện hôm nay | 10 phút |
| 14:15 | Phương | `/rui-ro`, dán tin vào nhóm | 3 phút |
| 15:00 | Huy | Chụp màn hình tài khoản | 2 phút |
| 15:30 | Hưng | `/chot-ngay`, dán tin KẾT QUẢ | 5 phút |

Linh không phải làm gì hằng ngày, ngoài đọc hai tin 14:15 và 15:30 trong nhóm. Quân cũng vậy, nhưng phải xem được tin nhắn từ 14:15 tới 14:45: có chữ **CẮT** là bán ngay.

## 7.5 Cuộc họp chốt: 45 phút, không hơn

| Phút | Ai nói | Nội dung |
|---|---|---|
| 0–3 | Quân | Quỹ đang ở đâu, còn bao nhiêu ngân sách lỗ, tối nay chốt gì |
| 3–35 | Mỗi mã 8 phút | Người viết 2 phút: vì sao mua, sự kiện ngày nào. Người phản biện 2 phút: vì sao KHÔNG. Hưng một phút, Phương một phút. Hỏi đáp 2 phút |
| 35–43 | Quân | Hỏi 7 câu ở mục D, rồi chốt: mua mã nào, giá tối đa, khối lượng |
| 43–45 | Quân | Đọc lại lệnh, Huy soát và nói "đúng" |

**Luật của cuộc họp**
- Ai cũng đã đọc hồ sơ. Không đọc hồ sơ trong giờ họp.
- Người viết **không** được phản biện mã của mình; người phản biện phải nói trước khi cả nhóm khen.
- Không bỏ phiếu. Quân nghe đủ rồi chốt. Chốt xong thì cả nhóm làm theo, kể cả người phản đối. Ý kiến phản đối được **ghi lại nguyên văn**.
- Hòa hoặc phân vân thì không mua.
- Đủ 3 người thì họp được, trong đó phải có người viết hoặc người phản biện.

## 7.6 Khi có người vắng

| Vắng | Người thay |
|---|---|
| Quân | Người phản biện của nhịp đó chốt, Hưng đặt lệnh |
| Linh | Quân viết hoặc phản biện |
| Huy | Quân phản biện |
| Hưng | Phương | 
| Phương | Hưng |

Báo trước khi vắng, càng sớm càng tốt. **Riêng 14:15 mỗi phiên không được phép không có ai canh.**

## 7.7 Bảy loại tin nhắn

Viết đúng mẫu để tìm lại được khi làm báo cáo. `/rui-ro` và `/chot-ngay` in sẵn hai mẫu; các mẫu còn lại Claude viết giúp.

```
TIN 8:45 6/1 | FPT: không có tin mới | VJC: báo sản lượng bay tháng 12, +8% (tên báo, link) | Hôm nay: mua nhịp 2
MUA nhịp 2 | ABC 1.200 cp, tối đa 40.000 | cắt 37.200 | bán 43.800 | trước 14:30
KHỚP 10:12 | MUA ABC 1.200 cp giá 39.900 | phí 143.640đ | ảnh: bang-chung/lenh/2027-01-06-ABC.png
RỦI RO 14:15 12/1 | Quỹ 487,0tr (−13,0tr) | Còn 17,0tr tới mốc dừng | Việc cần làm: CẮT ABC
CẮT ABC | bán hết 1.200 cp trước 14:45 | Quân xác nhận trong 5 phút
DỪNG | quỹ lỗ 30,4tr | bán hết active | Quân xác nhận
KẾT QUẢ 12/1 | Quỹ 487,2tr | Hôm nay −3,1tr | Từ đầu −12,8tr (−2,6%) | VN-Index −3,4%
```

## 7.8 Khi mọi thứ không theo kế hoạch

| Chuyện gì | Làm gì |
|---|---|
| Hồ sơ nộp trễ quá 2 giờ | Mã đó không được bàn trong tuần. Không có ngoại lệ, kể cả Quân thích |
| Giá ngày mua cao hơn giá tối đa | Không đuổi. 14:00 Quân quyết một lần: nâng giá hoặc bỏ |
| Có tin lớn sau cuộc họp, trước giờ mua | Huy báo ngay. Quân giữ hoặc hủy lệnh, không tự đổi sang mã khác |
| Tin quan trọng của mã đang giữ | Trong 2 giờ người viết hồ sơ trả lời một câu: luận điểm còn đúng không? Sai thì bán |
| Sàn ảo lỗi, không đặt được lệnh | Chụp màn hình, thử lại sau 15 phút, tới 14:20 vẫn lỗi thì báo cả nhóm |
| Claude hoặc nguồn giá hỏng | Tính tay theo [3.7](3-loc-co-phieu.md). Giá xem ở bảng điện |
| Hai người cãi nhau không dứt | Mỗi người viết một câu: "tôi đổi ý nếu thấy…". Tìm đúng dữ liệu đó. Không có dữ liệu thì Quân chốt |

## 7.9 Lịch cả dự án

| Giai đoạn | Thời gian | Kết quả cuối |
|---|---|---|
| 0. Chuẩn bị | 25–28/12 | 5 mã cố định đã mua, VaR và beta chính thức |
| 1. Nhịp 1 | 28/12–2/1 | Tối đa 2 mã theo khung chọn mã, bài AI 13 điểm |
| 2. Nhịp 2 | 4–8/1 | Tối đa 2 mã theo khung chọn mã |
| 3. Nhịp 3 | 11–15/1 | 2 mã cuối, bán hết nhịp 1 |
| 4. Bán và đóng sổ | 18/1–2/2 | Bán hết active 28/1, khóa Excel 31/1, mỗi người một trang ghi nhớ |
| 5. Báo cáo | 17/2–31/3 | Nộp ngày 29/3, sớm 2 ngày |

Lịch chi tiết từng giờ nằm trong [data/lich.csv](../data/lich.csv). Gõ lệnh của mình, ví dụ Huy gõ `/broker`, Claude đọc lịch và nói việc hôm nay.
