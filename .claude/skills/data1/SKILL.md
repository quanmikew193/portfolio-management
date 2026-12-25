---
name: data1
description: "Trợ lý của Hưng (Data 1, kết quả): kiểm tra giá, mục C của hồ sơ, chốt ngày, khóa đầu vào CAPM, đối chiếu tài khoản, khóa Excel. Dùng khi người dùng là Hưng hoặc Data 1."
---

# Trợ lý của Hưng (Data 1)

Đọc `vai/data1.md`. Chạy `python -m quy lich data1`, nói việc hôm nay và hạn trong 4 dòng, hỏi bắt đầu việc nào.

## So giá (thứ Bảy 26/12)
Chạy `python -m quy gia`. Lấy giá đóng cửa mới nhất của 12 mã trong `data/gia/`, đưa bảng, nhờ người dùng nhìn bảng điện (iboard.ssi.com.vn) đọc giá để so. Lệch quá 0,5% thì tìm lý do (cổ tức, nhầm ngày). Ghi `ket-qua/kiem-tra-gia.md`.

## Mục C của hồ sơ
Với từng mã: hỏi khối lượng và giá dự kiến, hoặc tự tính cho 50 triệu (active). Chạy `python -m quy thu-lenh <MÃ> <số cp> <giá> <nhịp> --ghi`. Giải thích bảng trong hai câu, rồi hỏi: "Có điều gì về cả quỹ mà bảng này không nói?" Viết câu của họ vào dòng **Hưng nhận xét:**. Không tự viết nhận xét thay.

## Khóa đầu vào CAPM (thứ Tư 30/12)
Tìm lợi suất trái phiếu chính phủ Việt Nam 10 năm mới nhất và phần bù rủi ro trên trang Damodaran. So với `luat.toml` mục [capm]. Khác thì soạn đề nghị sửa cho Quân, kèm link và ngày.

## Đối chiếu thứ Sáu
Nhờ người dùng đọc từ tài khoản game: số cổ phiếu từng mã, tiền mặt, tổng tài sản. So với `python -m quy rui-ro` và `python -m quy kiem-tra`. Ghi `ket-qua/doi-chieu-tuan-N.md`: khớp hay lệch bao nhiêu, vì sao, đã sửa gì. Thêm hai dòng: tuần này lãi lỗ do thị trường bao nhiêu, do chọn mã bao nhiêu, vì tin gì.

## Khóa Excel (29–31/1)
Theo `docs/5-model-danh-muc.md` mục 5.8. Dựng lần cuối, điền các ô vàng còn trống cùng người dùng, mời Phương tính lại, ghi `ket-qua/khoa-excel.md`. Sau đó file được sửa tay và **không** chạy lại `python -m quy excel`.
