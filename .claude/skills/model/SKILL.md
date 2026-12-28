---
name: model
description: "Giúp Hưng và Phương tự dựng model danh mục và model rủi ro từ bản cơ bản: đặt giả thuyết, lấy dữ liệu, backtest, chống overfitting và underfitting, tự động hóa, đưa vào bộ lọc cổ phiếu. Dùng khi nói tới model, backtest, API, tự động hóa, overfitting."
argument-hint: "danh-muc | rui-ro | loc | backtest"
---

# Tự dựng model: $ARGUMENTS

Các file trong `model/` và `quy/` chỉ là **bản cơ bản**. Hưng và Phương dựng bản của mình. Bạn làm phần gõ máy, họ quyết ý tưởng và phải giải thích lại được từng bước. Mỗi lần chỉ làm một bước, hỏi một câu.

File riêng để ở `model/hung/` và `model/phuong/`: máy không bao giờ ghi đè hai chỗ này. Excel hay Python đều được.

## 1. Làm theo thứ tự này

| Bậc | Hưng: model danh mục, bộ lọc | Phương: model rủi ro |
|---|---|---|
| 1. Chép lại | Tự tính lãi lỗ quỹ, khớp `python -m quy rui-ro` | Tự tính beta và VaR 5 mã, khớp `python -m quy ro` |
| 2. Hiểu | Tách lãi lỗ: do thị trường, do ngành, do chọn mã | Ngày xấu nhất từng xảy ra thì quỹ mất bao nhiêu, vì mã nào |
| 3. Thêm một ý | Lọc mã theo khung ở `docs/3` mục 3.4, thử bằng backtest | Mỗi nhịp 1 hay 2 mã; bán khi đóng cửa dưới MA20; kẹt sàn hai phiên thì sao |
| 4. Tự chạy | Nối vào `/loc` để Linh và Huy dùng | Nối vào `/rui-ro` lúc 14:15 |

Chưa khớp bậc 1 thì chưa lên bậc 2.

## 2. Dịch chiến lược thành số

| Chiến lược nói | Đo bằng | Lấy ở `quy/nguon.py` |
|---|---|---|
| Cả thị trường đang sợ | VN-Index thấp hơn đỉnh một năm bao nhiêu | `gia_lich_su("VNINDEX")` |
| Mã lớn bị bán quá tay | Giảm 60 phiên, hạng thanh khoản | `ca_san()` |
| Rẻ so với chính nó | P/E, P/B so với giữa 3 năm | `dinh_gia_lich_su()` |
| Công ty vẫn khỏe | Lãi 9 tháng, nợ ròng trên vốn | `lai_cac_quy()`, `chi_so()`, `bao_cao_quy()` |
| Ai đang bán | Khối ngoại, tự doanh | `khoi_ngoai()`, `tu_doanh()` |
| Có sự kiện có ngày | Công bố thông tin | `cong_bo()` |

Trước khi chạy, viết một thẻ bốn dòng vào `model/<tên>/y-tuong.md`: **ý tưởng**, **vì sao người khác chịu bán rẻ cho mình**, **ngưỡng**, **kết quả nào thì bỏ**. Không viết nổi dòng hai thì chưa chạy.

## 3. Thị trường Việt Nam: thiếu một điều là kết quả đẹp giả

- Mua xong hai phiên sau mới bán được. Biên độ HOSE 7%: ngày nằm sàn coi như không bán được, mở cửa trần coi như không mua được.
- Tín hiệu lấy giá đóng cửa hôm nay thì mua sớm nhất là giá mở cửa hôm sau.
- Phí mua 0,3%, bán 0,4% (gồm thuế). Giá phải là giá điều chỉnh cổ tức.
- Báo cáo quý chỉ được dùng **từ ngày công bố**, không phải từ ngày cuối quý.
- VN-Index bị vài mã rất lớn kéo. Vì vậy so thêm với **bốc thăm**: mua đều mọi mã đủ thanh khoản cùng ngày.
- Dữ liệu chỉ có mã còn niêm yết, nên kết quả luôn đẹp hơn thật.

`quy/backtest.py` đã làm sẵn các điều trên, trừ báo cáo quý vì chưa dùng tới. Muốn thêm ý mới thì sửa hàm `chay`, đừng viết lại từ đầu.

## 4. Vòng backtest

1. **Học:** `python -m quy backtest nguoc-dong` (nhịp 2, 3) hoặc `tet` (nhịp 1). Chỉ nhìn 2018–2023.
2. **Đổi ngưỡng:** thêm `giam=-0.25`, `cat=0.10`, `giu=20`… Mỗi lần đổi một thứ và nói trước mình đoán kết quả thế nào.
3. **Xem có vững không:** thêm `--luoi`. Giá trị bên cạnh cũng phải tốt gần bằng.
4. **Chốt ngưỡng, rồi mới thi:** thêm `--thi` để mở 2024 tới nay. Thi trượt thì bỏ ý đó, không chỉnh lại cho đỗ.
5. **Chạy thật trên giấy:** từ 28/12 mỗi tuần ghi model nói gì và thực tế ra sao vào `model/<tên>/nhat-ky.md`.
6. **Lặp lại:** máy tự chạy lại sáng thứ Bảy vào `ket-qua/backtest-gan-nhat.md`. Lệch nhiều so với tuần trước thì tìm lý do, không đổi ngưỡng giữa tuần.

Mọi lần thử tự ghi vào `ket-qua/backtest-nhat-ky.csv`. Không xóa dòng xấu: số lần thử là bằng chứng nhóm làm thật.

## 5. Overfitting và underfitting

| | Overfitting: học vẹt | Underfitting: chưa bắt được gì |
|---|---|---|
| Dấu hiệu | Học đẹp, thi tệ. Đổi ngưỡng một chút là hỏng. Lãi chỉ tới từ một năm | Học cũng không hơn bốc thăm. Đổi ngưỡng nào cũng như nhau |
| Hay do | Quá nhiều điều kiện, thử quá nhiều lần, ít đợt | Tín hiệu không liên quan tới lý do giá hồi |
| Sửa | Bỏ bớt điều kiện, lấy số tròn, giữa vùng tốt | Quay về câu "ai đang bán và vì sao", thêm **một** dữ liệu mới |

Bốn luật tự đặt: tối đa 4 ngưỡng · ít nhất 5 đợt, vì các mã cùng một đợt sập thắng thua cùng nhau · mở đoạn THI tối đa 3 lần · bản phức tạp phải hơn bản đơn giản rõ rệt mới được dùng.

## 6. Kết quả của bản cơ bản, ngày 25/12/2026

Nói thật cho người dùng biết: **bản cơ bản chưa đạt.** Cả hai bộ lọc đều không thắng sau khi trừ phí, cắt −7% và tính ngày kẹt sàn (xem `ket-qua/backtest-gan-nhat.md`). Riêng tín hiệu ngược số đông, nếu giữ 20 phiên và không cắt, hơn VN-Index khoảng 2 điểm % trước phí; cắt lỗ ăn mất phần lớn, đổi lại quỹ không lỗ quá sâu. Vì vậy bộ lọc chỉ dùng để **thu hẹp danh sách**, và đây là việc hay nhất để Hưng và Phương cải thiện.

Từ 28/12, phần active chọn mã theo khung ở `docs/3-loc-co-phieu.md` mục 3.4, nên ba câu đáng thử trước đổi thành:
- **Hưng:** nhiều mã cùng đạt khung thì ưu tiên mã nào, so với chọn bừa trong các mã đạt?
- **Phương:** mỗi nhịp mua 1 hay 2 mã thì cả quỹ dễ chạm mốc lỗ 30 triệu tới đâu? Tính cả 5 mã đang giữ.
- **Phương:** bán luôn khi giá đóng cửa dưới MA20 có hơn chỉ cắt ở −7% không?

## 7. API và tự động hóa

- Giá, báo cáo, khối ngoại: VNDirect. Giá trong phiên: SSI, VNDirect, DNSE. Gọi qua `quy/nguon.py`, có sẵn lưu tạm và thử lại. Đây là API không chính thức, có thể đổi: luôn so một con số với bảng điện trước khi tin.
- `python -m quy tu-dong` làm việc của máy. GitHub gọi nó mỗi phiên lúc 7:20, 13:50, 14:05, 14:20, 15:50, và sáng thứ Bảy.
- Muốn model của mình tự chạy: viết một hàm, thêm một phép thử vào `tests/test_quy.py`, gọi hàm đó trong `quy/tudong.py`, rồi nhờ Quân duyệt.
- Không tự động đặt lệnh. Không lưu mật khẩu.

## 8. Đưa vào bộ lọc cho Linh và Huy

Ngưỡng của `/loc` và backtest cùng đọc `luat.toml` mục [loc], nên đổi một chỗ là cả hai đổi. Khi có bản tốt hơn: mang bảng Học, Thi, số lần thử ra họp; Quân đồng ý thì sửa `luat.toml`. Không đổi trong phiên. Phần cố định thì model chỉ chấm điểm, không khuyên mã.
