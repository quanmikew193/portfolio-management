![Quỹ 500 triệu](assets/bia.svg)

Bộ não chung của nhóm: chiến lược, luật, bộ lọc, model, hồ sơ, sổ lệnh và báo cáo ở một chỗ. Claude của cả năm người đọc cùng một nơi này, nên ai hỏi cũng nhận cùng một luật.

## Bấm tên của bạn

Claude mở ra với repo và lệnh có sẵn. Bấm gửi, nó nói hôm nay bạn có việc gì và làm cùng bạn.

<a href="https://claude.ai/code?prompt=%2Fpm&repositories=quanmikew193/quy-500-trieu"><img src="assets/nut-pm.svg" alt="Quân, PM: mua hay bỏ?" width="240"></a>
<a href="https://claude.ai/code?prompt=%2Fanalyst&repositories=quanmikew193/quy-500-trieu"><img src="assets/nut-analyst.svg" alt="Linh, Analyst: rẻ thật không?" width="240"></a>
<a href="https://claude.ai/code?prompt=%2Fbroker&repositories=quanmikew193/quy-500-trieu"><img src="assets/nut-broker.svg" alt="Huy, Analyst &amp; Broker: ai đang bán?" width="240"></a><br>
<a href="https://claude.ai/code?prompt=%2Fdata1&repositories=quanmikew193/quy-500-trieu"><img src="assets/nut-data1.svg" alt="Hưng, Data 1: danh mục đổi ra sao?" width="240"></a>
<a href="https://claude.ai/code?prompt=%2Fdata2&repositories=quanmikew193/quy-500-trieu"><img src="assets/nut-data2.svg" alt="Phương, Data 2: sai thì mất bao nhiêu?" width="240"></a>

**Lần đầu vào?** Làm [bốn bước cài đặt](docs/8-dung-claude.md#81-bắt-đầu-trong-10-phút) (khoảng 10 phút, không cần biết lập trình), rồi [gõ `/bat-dau`](https://claude.ai/code?prompt=%2Fbat-dau&repositories=quanmikew193/quy-500-trieu).

**Tối nay 25/12:** [lời nói 30 phút](hop/2026-12-25-khoi-dong.md) · [biên bản](hop/2026-12-25-bien-ban.md) · [14 slide](hop/2026-12-25-slide.pdf)

## Ai làm gì

| Ai | Việc chính |
|---|---|
| **Linh, Huy** | Chọn cổ phiếu theo chiến lược và đặt lệnh. Linh tìm mã, Huy kiểm tra lại, nhịp Tết thì đổi vai. Huy đặt lệnh |
| **Hưng** | Model danh mục: quỹ đang lãi hay lỗ, vì mã nào |
| **Phương** | Model rủi ro: nếu sai thì mất bao nhiêu, mã nào phải cắt |
| **Quân** | Theo dõi mọi người, vướng gì thì cùng gỡ, hỗ trợ chiến lược |

Số của Hưng là đầu vào của Phương. Phương tính lại một lần để bắt lỗi giúp Hưng.

## Chiến lược trong một phút

Mua công ty lớn đang bị bán rẻ vì cả thị trường sợ. Chia ba nhịp vì không ai biết đáy ở đâu. Giảm 7% thì cắt.

| | Cố định | Nhịp 1 | Nhịp 2 | Nhịp 3 |
|---|---|---|---|---|
| **Tiền** | 200 triệu | 100 triệu | 100 triệu | 100 triệu |
| **Mua** | 28/12, 5 mã VN30 | 31/12, 2 mã | 6/1, 2 mã | 13/1, 2 mã |
| **Kiểu mã** | Rẻ, chắc, ít biến động | Đi lại, ăn uống đang khỏe hơn VN-Index | Mã lớn bị bán quá tay, có sự kiện có ngày | Như nhịp 2 |
| **Bán** | Không được bán | Muộn nhất 15/1 | Muộn nhất 28/1 | Muộn nhất 28/1 |

- **Không** ngân hàng, bất động sản. Không mua thêm để hạ giá vốn. Tối đa 2 mã một ngành.
- **Không có mã đạt thì giữ tiền mặt.** Mã nào cũng phải có lý do, có người kiểm tra lại và được cả nhóm chốt.
- Mọi con số nằm trong [luat.toml](luat.toml). Chỉ đổi ở cuộc họp của nhóm.

Vì sao như vậy: [1. Chiến lược](docs/1-chien-luoc.md) · [2. Chia tiền và rủi ro](docs/2-chia-tien-va-rui-ro.md)

## Quỹ đang ở đâu

[![Quỹ và VN-Index](assets/quy.svg)](BANG-DIEU-KHIEN.md)

Đang giữ gì, còn bao nhiêu ngân sách lỗ, ai có việc gì hôm nay: **[Bảng điều khiển](BANG-DIEU-KHIEN.md)**. Máy tự cập nhật mỗi sáng và sau mỗi phiên.

## Một mã đi từ ý tưởng tới lệnh mua

```mermaid
flowchart LR
  A["Lọc<br/>400 mã còn 10"] --> B["A. Hồ sơ<br/>Linh"]
  B --> C["B. Phản biện<br/>Huy"]
  B --> D["C. Số liệu<br/>Hưng, Phương"]
  C --> E{"D. Họp chốt<br/>Quân quyết"}
  D --> E
  E -->|mua| F["Lệnh sáng hôm sau<br/>Huy"]
  E -->|bỏ| G["Tiền mặt"]
  F --> H["14:15 mỗi phiên<br/>Phương canh"]
```

Cả bốn mục A, B, C, D nằm trong một file. Xem một [hồ sơ mẫu đã làm xong](mau/vi-du-ho-so.md): mã máy chấm 3/4 mà nhóm vẫn bỏ. Nhịp 1 thì Huy viết, Linh phản biện.

## Tìm gì ở đâu

| Cần | Mở |
|---|---|
| Cách lọc cổ phiếu, từng bước | [docs/3](docs/3-loc-co-phieu.md), kết quả trong [ket-qua](ket-qua/) |
| Cách định giá một mã | [docs/4](docs/4-dinh-gia-mot-ma.md), [file ví dụ](mau/vi-du-dinh-gia-FPT.xlsx) |
| Model danh mục: beta, VaR, CAPM | [docs/5](docs/5-model-danh-muc.md), [file Excel](model/danh-muc-500tr.xlsx) |
| Model rủi ro: phải bán mã nào, sai thì mất bao nhiêu | [bản chạy thử](mau/vi-du-rui-ro.xlsx); bản thật là `model/rui-ro.xlsx`, tự có sau lệnh mua đầu tiên |
| Từng dòng điểm của thầy, đạt bằng cách nào | [docs/6](docs/6-yeu-cau-cua-thay.md) |
| Ai làm gì, khi nào | [docs/7](docs/7-nhip-lam-viec.md), [lịch đầy đủ](data/lich.csv), trang từng vai trong [vai](vai/) |
| Dùng Claude sao cho đúng | [docs/8](docs/8-dung-claude.md) |
| Viết báo cáo | [docs/9](docs/9-bao-cao.md) |
| Con số này ở đâu ra | [docs/10](docs/10-bang-chung.md) |
| Hồ sơ từng mã | [ho-so](ho-so/) |
| Việc của cả nhóm, theo sáu giai đoạn, tích được | [Issues](https://github.com/quanmikew193/quy-500-trieu/issues) |
| Biên bản, quyết định | [hop](hop/), [data/quyet-dinh.csv](data/quyet-dinh.csv) |

## Không dùng được lệnh?

- Nhắn thẳng cho Claude: *"Đọc CLAUDE.md, mình là Huy, hôm nay mình có việc gì?"* Kết quả như nhau.
- Claude báo không lấy được giá: chưa mở mạng, xem [mục 8.1](docs/8-dung-claude.md#81-bắt-đầu-trong-10-phút).
- Claude hoặc nguồn giá hỏng hẳn: [lọc bằng tay](docs/3-loc-co-phieu.md#37-nếu-công-cụ-hỏng-thì-lọc-bằng-tay).

---

*Bài tập mô phỏng trên sàn ảo Vietstock, không phải lời khuyên đầu tư. Repo và phần mềm trong đó được làm cùng Claude; báo cáo sẽ khai báo việc này theo yêu cầu của thầy.*
