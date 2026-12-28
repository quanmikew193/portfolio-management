![Quỹ 500 triệu](assets/bia.svg)

## Bấm tên của bạn

<a href="https://claude.ai/code?prompt=%2Fpm&repositories=quanmikew193/portfolio-management"><img src="assets/nut-pm.svg" alt="Quân, PM: mua hay bỏ?" width="240"></a>
<a href="https://claude.ai/code?prompt=%2Fanalyst&repositories=quanmikew193/portfolio-management"><img src="assets/nut-analyst.svg" alt="Linh, Analyst: rẻ thật không?" width="240"></a>
<a href="https://claude.ai/code?prompt=%2Fbroker&repositories=quanmikew193/portfolio-management"><img src="assets/nut-broker.svg" alt="Huy, Analyst &amp; Broker: ai đang bán?" width="240"></a><br>
<a href="https://claude.ai/code?prompt=%2Fdata1&repositories=quanmikew193/portfolio-management"><img src="assets/nut-data1.svg" alt="Hưng, Data 1: danh mục đổi ra sao?" width="240"></a>
<a href="https://claude.ai/code?prompt=%2Fdata2&repositories=quanmikew193/portfolio-management"><img src="assets/nut-data2.svg" alt="Phương, Data 2: sai thì mất bao nhiêu?" width="240"></a>

Claude mở ra, nói hôm nay bạn có việc gì và làm cùng bạn. Lần đầu thì [bắt đầu ở đây](https://claude.ai/code?prompt=%2Fbat-dau&repositories=quanmikew193/portfolio-management).

**Nút không chạy?** Mở Claude Code, nhắn: *"Tải https://github.com/quanmikew193/portfolio-management về, mình là Linh, hôm nay mình có việc gì?"* Cách cài: [hướng dẫn 10 phút](docs/8-dung-claude.md). Muốn lưu bài lên đây thì nhờ Quân thêm bạn vào repo.

## Ai làm gì, gõ gì

| Ai | Việc | Gõ |
|---|---|---|
| **Linh** | Lọc mã, viết lý do, định giá, chia tiền | `/analyst` → `/loc` → `/ho-so` → `/dinh-gia` → `/chia-tien` |
| **Huy** | Kiểm tra lại mã của Linh. Nhịp Tết thì tự tìm mã | `/broker` → `/phan-bien` |
| **Hưng** | Tự dựng model danh mục, thử và cải thiện bộ lọc | `/data1` → `/model` → `/chot-ngay` |
| **Phương** | Tự dựng model rủi ro, báo mã phải cắt | `/data2` → `/model` → `/rui-ro` |
| **Quân** | Theo dõi, gỡ vướng, chốt mua, đặt lệnh | `/pm` → `/hop` → `/lenh` |

Xong việc gì thì gõ `/luu`.

## Chiến lược trong một phút

Phần cố định giữ công ty lớn cho chắc. Phần active chỉ mua mã đang có xu hướng tăng, không bắt đáy, chia ba nhịp. Giảm 7% thì cắt.

| | Cố định | Nhịp 1 | Nhịp 2 | Nhịp 3 |
|---|---|---|---|---|
| **Tiền** | 200 triệu | 100 triệu | 100 triệu | 100 triệu |
| **Mua** | 28/12, 5 mã VN30 | 31/12, 2 mã | 6/1, 2 mã | 13/1, 2 mã |
| **Kiểu mã** | Rẻ, chắc, ít biến động | Đang có xu hướng tăng, theo [khung chọn mã](docs/3-loc-co-phieu.md) mục 3.4 | Như nhịp 1 | Như nhịp 1 |
| **Bán** | Không được bán | Muộn nhất 15/1 | Muộn nhất 28/1 | Muộn nhất 28/1 |

- **Không** ngân hàng, bất động sản. Không mua thêm để hạ giá vốn. Tối đa 2 mã một ngành.
- **Không có mã đạt thì giữ tiền mặt.** Mã nào cũng phải có lý do, có người kiểm tra lại và được cả nhóm chốt.
- Mọi con số nằm trong [luat.toml](luat.toml). Chỉ đổi ở cuộc họp của nhóm.

## Quỹ đang ở đâu

[![Quỹ và VN-Index](assets/quy.svg)](BANG-DIEU-KHIEN.md)

Đang giữ gì, còn được lỗ bao nhiêu, ai có việc gì: **[Bảng điều khiển](BANG-DIEU-KHIEN.md)**, máy tự cập nhật.

## Cần đọc thêm

| Cần | Mở |
|---|---|
| Vì sao chọn chiến lược này, chia tiền ra sao | [Chiến lược](docs/1-chien-luoc.md) · [Tiền và rủi ro](docs/2-chia-tien-va-rui-ro.md) |
| Lọc và định giá một mã | [Lọc](docs/3-loc-co-phieu.md) · [Định giá](docs/4-dinh-gia-mot-ma.md) · [Hồ sơ mẫu](mau/vi-du-ho-so.md) · [File định giá mẫu](mau/vi-du-dinh-gia-FPT.xlsx) |
| Model cơ bản để dựng tiếp | [Công thức](docs/5-model-danh-muc.md) · [Danh mục](model/danh-muc-500tr.xlsx) · [Rủi ro](mau/vi-du-rui-ro.xlsx) · [Backtest gần nhất](ket-qua/backtest-gan-nhat.md) |
| Bài nộp | [Yêu cầu của thầy](docs/6-yeu-cau-cua-thay.md) · [Báo cáo](docs/9-bao-cao.md) · [Lịch](docs/7-nhip-lam-viec.md) · [Nguồn của các con số](docs/10-bang-chung.md) |

---

*Bài tập mô phỏng trên sàn ảo Vietstock, không phải lời khuyên đầu tư. Repo được làm cùng Claude; báo cáo sẽ khai báo việc này.*
