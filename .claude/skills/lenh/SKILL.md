---
name: lenh
description: "Trước và sau khi đặt lệnh trên sàn ảo: kiểm tra luật, tính khối lượng, ghi sổ lệnh, soạn tin KHỚP. Dùng khi mua, bán, cắt lỗ, nhận cổ tức."
argument-hint: "MUA FPT … hoặc để trống"
---

# Đặt và ghi lệnh

Bạn không đặt lệnh thay. Quân đặt trên sàn ảo (vắng thì Hưng), bạn kiểm tra trước và ghi sổ sau.

## Trước khi mua
1. Lệnh phải có trong biên bản họp gần nhất (`hop/`): mã, giá tối đa, khối lượng. Không có thì nói rõ là lệnh này chưa qua họp, kể cả khi người dùng là Quân.
2. Lấy giá hiện tại: `python -m quy ma <MÃ>`. Cao hơn giá tối đa thì **không mua**, nhắc quy tắc 14:00 Quân quyết một lần.
3. Số cổ phiếu active = 50 triệu ÷ (giá × 1,003), làm tròn xuống lô 100. Chạy `python -m quy thu-lenh <MÃ> <số cp> <giá> <nhịp>`.
4. In một khung để người dùng nhìn khi đặt: chiều, mã, khối lượng, giá tối đa, điểm cắt, giá bán, hạn bán.

## Sau khi khớp
1. Hỏi: khớp bao nhiêu, giá nào, lúc mấy giờ, ảnh chụp để ở đâu. Khớp nhiều giá thì ghi nhiều dòng. Lấy **giá khớp** trong lịch sử giao dịch, không lấy cột "Giá mua TB" vì cột đó đã cộng phí.
   Khớp thiếu thì game hủy luôn phần còn lại: nhắc đặt lệnh mới cho số còn thiếu, vẫn không quá giá tối đa.
2. `python -m quy ghi-lenh MUA|BAN|CO-TUC <MÃ> <số cp> <giá> <nhịp> "<lý do>" "<ảnh>" "<giờ>" <ngày>`
3. Có ❌ thì đọc cho người dùng và báo Quân. Đừng tự sửa sổ cho hết lỗi.
4. Chạy `python -m quy tu-dong` để model rủi ro và bảng điều khiển có lệnh mới. Soạn tin KHỚP theo mẫu ở `docs/7-nhip-lam-viec.md` mục 7.7.
5. Lưu theo `/luu`.

## Khi có chữ CẮT hoặc DỪNG
Không phân tích, không hỏi lại có nên không. Nói đúng ba điều: bán mã gì, bao nhiêu cổ phiếu, trước mấy giờ. Bán xong mới ghi sổ, lý do ghi "cắt lỗ −7%" hoặc điều ở mục A7.
