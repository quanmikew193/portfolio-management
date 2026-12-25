---
name: ro
description: "Thử một rổ cố định 5 mã: beta, CAPM, VaR 99% một ngày, tương quan, tháng tệ nhất, luật của đề. Dùng khi ghép danh mục hoặc tính VaR, beta."
argument-hint: "FPT=40tr VNM=40tr …"
---

# Thử rổ cố định: $ARGUMENTS

1. Chạy `python -m quy ro <MÃ>=<số cp hoặc số tiền>tr …`, ví dụ `python -m quy ro FPT=40tr VNM=40tr`. Người dùng chỉ đưa tên mã thì chia đều cho đủ 200 triệu gồm phí.
2. Đọc kết quả cho người dùng theo thứ tự: luật nào ❌; hai mã nào đi cùng nhau nhất và nghĩa là gì; tháng tệ nhất so với mức cố định được giảm; VaR bằng tiền; CAPM trong kỳ.
3. Luôn đề nghị thử **ít nhất hai phương án khác** để so sánh: đổi một mã, hoặc đổi tỷ trọng. Lập bảng so sánh các phương án: beta, VaR, tháng tệ nhất, tương quan cao nhất. Không nói phương án nào nên chọn; nói mỗi phương án đánh đổi cái gì.
4. Lưu tất cả phương án vào `ket-qua/ro-de-xuat.md`, có ngày giờ và người thử.
