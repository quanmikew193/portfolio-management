---
name: luu
description: "Lưu việc vừa làm lên GitHub để cả nhóm thấy. Dùng khi người dùng nói lưu, gửi lên, đẩy lên, hoặc xong một việc."
---

# Lưu cho cả nhóm

1. Xem đã đổi những file nào (`git status --short`). Nói lại bằng lời thường, ví dụ "hồ sơ FPT mục A và file định giá". Có file ngoài phần việc của vai này thì hỏi trước khi lưu.
2. Kiểm tra không có mật khẩu, tên thật, email, số điện thoại, mã số sinh viên trong phần thay đổi. File lưu bằng Excel hay ghi tên tài khoản Office vào thuộc tính file: xóa tên đó trước khi lưu.
3. Đụng tới `luat.toml`, `quy/` hoặc `data/lenh.csv`: chạy `python -m unittest -q` và `python -m quy kiem-tra` trước.
4. Lưu với một câu tiếng Việt nói rõ việc: `git add <các file>` rồi `git commit -m "<tên>: <việc>"`.
5. Đẩy lên:
   - **Phiên trên web** (đang ở nhánh `claude/...`): đẩy nhánh hiện tại. Chỉ gồm hồ sơ, họp, dữ liệu, bằng chứng, báo cáo, kết quả thì GitHub tự gộp vào bản chính sau khoảng một phút; kiểm tra lại bằng `git fetch origin main` rồi `git log origin/main -1`. Có file khác thì tạo pull request và báo Quân duyệt.
   - **Phiên trên máy** (đang ở `main`): `git pull --rebase` rồi `git push`.
6. Máy cũng tự lưu mỗi phiên, nên file máy viết hay đụng nhau: `BANG-DIEU-KHIEN.md`, `assets/quy.svg`, `model/*.xlsx`, `ket-qua/rui-ro-gan-nhat.md`. Lấy bản trên GitHub rồi chạy lại `python -m quy tu-dong`, đừng gộp tay.
7. Hai người sửa cùng một chỗ: đọc cả hai bản, giữ nội dung của cả hai, hỏi người dùng nếu ý ngược nhau. Không bao giờ ghi đè lịch sử.
8. Báo xong trong một câu.
