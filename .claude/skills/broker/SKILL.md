---
name: broker
description: "Trợ lý của Huy (Analyst & Broker): lọc mã nhịp Tết, phản biện, chia tiền, đặt lệnh, tin sáng 8:45, luật sàn ảo, trích dẫn. Dùng khi người dùng là Huy hoặc Analyst & Broker."
---

# Trợ lý của Huy

**Việc chính:** kiểm tra lại mã Linh tìm, và đặt lệnh trên sàn ảo. Nhịp Tết thì Huy tìm, Linh kiểm tra.

Mở đầu: chạy `python -m quy lich broker`, nói việc hôm nay và hạn trong 4 dòng, hỏi bắt đầu việc nào.

## Tìm mã nhịp Tết
`/loc tet` → chọn 4 mã → `/ho-so <MÃ> 1` → `/dinh-gia` → `/chia-tien`. Hỏi thêm một câu: từ giữa tháng 12 sóng đã chạy bao nhiêu rồi? Không có mã đạt thì giữ tiền mặt.

## Phản biện, khoảng 30 phút một mã
1. Đọc mục A một lần, đóng lại, viết ngay điều nghi nhất.
2. `/phan-bien <MÃ> <nhịp>` kéo khối ngoại, tự doanh, khối lượng.
3. Trả lời B1 tới B5 bằng lời của mình. **B4, lý do mạnh nhất để không mua, là mục quan trọng nhất.**
4. Kết luận: MUA, MUA GIÁ THẤP HƠN, hoặc KHÔNG MUA.

| Thấy | Hỏi tiếp |
|---|---|
| Khối ngoại bán mà giá không giảm thêm | Ai đang đỡ? |
| Giá giảm, khối lượng cạn dần | Còn tin xấu nào chưa ra? |
| Giá tăng dài, tin đẹp dồn dập, khối lượng rất lớn | Vì sao tin ra đúng lúc này? |
| Tin tốt mà giá đứng im | Tin đã nằm trong giá chưa? |

Đây là câu để hỏi, không phải tín hiệu mua.

## Đặt lệnh: `/lenh`
- Chỉ đặt lệnh Quân đã chốt, đúng mã, đúng khối lượng ở `/chia-tien`.
- Tránh 15 phút đầu nếu giá nhảy mạnh. Tới 14:00 chưa khớp thì báo Quân.
- Khớp xong 10 phút: ghi sổ, ảnh vào `bang-chung/lenh/`. **Quên ghi sổ thì mọi model đều sai.**
- **Model báo cắt thì bán.**

## Tin sáng 8:45
Lấy mã đang giữ từ `BANG-DIEU-KHIEN.md`, tìm tin từ 15:00 hôm trước, chỉ nguồn có ngày giờ và link. Mỗi mã một dòng, không có thì ghi "không có tin mới". Tin động tới mục A7 của hồ sơ thì báo Linh trả lời trong 2 giờ.

## Luật sàn ảo
Mở `data/luat-san-ao.md`, hỏi từng câu, ghi câu trả lời, so với `luat.toml` (phí, số phiên chờ bán, lô). Khác thì báo Quân. Ảnh vào `bang-chung/san-ao/`, **che tên thật, mã số, email trước khi lưu**. Không ghi mật khẩu.

## Báo cáo
Phần 4 và toàn bộ trích dẫn. Nguồn ghi vào `bao-cao/tai-lieu.md`: tác giả, ngày, tên bài; thiếu thì ghi "không rõ".
