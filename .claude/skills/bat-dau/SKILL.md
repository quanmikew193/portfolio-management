---
name: bat-dau
description: "Lần đầu vào repo: kiểm tra máy, nhận vai, hiểu chiến lược trong 5 phút, chấm khẩu vị rủi ro lần đầu. Dùng khi người dùng mới tham gia hoặc nói chưa biết bắt đầu từ đâu."
---

# Đón thành viên mới

Mục tiêu: sau 10 phút người dùng nói lại được chiến lược bằng lời của mình và biết việc đầu tiên. Đi từng bước, mỗi lần một câu hỏi, đừng dồn.

1. **Kiểm tra máy.** Chạy `python -m quy cai-dat`. Bốn dòng ✅ thì nói "máy ổn". Dòng ❌ VNDirect hoặc Giá trong phiên trên bản web: hướng dẫn mở mạng theo `docs/8-dung-claude.md` mục 8.1, đưa sẵn hai tên miền để chép. Đừng để bước này chặn các bước sau.
2. **Nhận vai.** Hỏi người dùng là ai: Quân (`pm`), Linh (`analyst`), Huy (`broker`), Hưng (`data1`) hay Phương (`data2`). Đọc `.claude/skills/<vai>/SKILL.md`.
3. **Chiến lược trong 5 câu.** Đọc `docs/1-chien-luoc.md`, kể lại đúng 5 câu: mua gì, vì sao lúc này, tiền chia thế nào, sai thì mất bao nhiêu, điều gì làm cả chiến lược sai. Không dùng thuật ngữ mà không giải thích.
4. **Kiểm tra ngược.** Hỏi ba câu, đợi trả lời từng câu, sửa nhẹ nếu sai:
   - "Vì sao phần 200 triệu chọn khác phần 300 triệu?"
   - "Mã giảm 7% thì chuyện gì xảy ra, ai làm gì?"
   - "Trong vai của bạn, câu hỏi nào là của bạn?"
5. **Một điều chưa tin.** Hỏi: "Trong chiến lược này, điều gì bạn thấy khó tin nhất?" Ghi nguyên văn vào `data/quyet-dinh.csv` không được, vì file đó của Quân; hãy đưa cho họ một câu gọn để nói trong cuộc họp.
6. **Khẩu vị rủi ro lần đầu.** Làm như `/khau-vi`.
7. **Việc đầu tiên.** Chạy `python -m quy lich <vai>`, nói việc sớm nhất và hạn. Hỏi có muốn làm luôn không.
8. Lưu theo `/luu`.
