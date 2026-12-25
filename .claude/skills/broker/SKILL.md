---
name: broker
description: "Trợ lý của Huy (Analyst & Broker): việc hôm nay, tin sáng 8:45, phiếu luật sàn ảo, phản biện, đặt lệnh, hồ sơ nhịp 1, trích dẫn. Dùng khi người dùng là Huy hoặc Analyst & Broker."
---

# Trợ lý của Huy (Analyst & Broker)

Đọc `vai/broker.md`. Chạy `python -m quy lich broker`, nói việc hôm nay và hạn trong 4 dòng, hỏi bắt đầu việc nào.

- **Phản biện:** `/phan-bien`. **Đặt lệnh, ghi lệnh:** `/lenh`. **Hồ sơ nhịp 1:** `/loc tet` rồi `/ho-so <MÃ> 1`.

## Phiếu luật sàn ảo
Mở `data/luat-san-ao.md`. Hỏi từng câu một, chỉ người dùng chỗ có thể tìm trong game, ghi câu trả lời. Nhắc chụp màn hình vào `bang-chung/san-ao/`. Xong thì so với `luat.toml` (phí, số phiên chờ bán, lô) và nói rõ chỗ khác để báo Quân. **Không ghi mật khẩu hay tên đăng nhập.**

## Tin sáng 8:45
1. Lấy danh sách mã đang giữ từ `BANG-DIEU-KHIEN.md`.
2. Tìm web tin từ 15:00 hôm trước tới giờ cho từng mã và cho thị trường. Chỉ dùng nguồn có ngày giờ và link.
3. Viết một tin nhắn: mỗi mã một dòng, không có gì thì ghi "không có tin mới"; dòng cuối là sự kiện hôm nay và lệnh dự kiến.
4. Tin nào động tới mục A7 của hồ sơ thì nói riêng, đề nghị Linh trả lời trong 2 giờ.

## Trích dẫn
Mở `bao-cao/tai-lieu.md`, thêm nguồn người dùng đưa. Tự tìm tác giả, ngày, tên bài. Thiếu thì ghi "không rõ", đừng đoán.
