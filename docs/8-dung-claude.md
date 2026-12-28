# 8. Dùng Claude cho đúng

## 8.1 Bắt đầu trong 10 phút

Bạn cần: tài khoản Claude Pro, tài khoản GitHub đã được Quân mời vào repo. **Không cần biết lập trình.**

### Cách A: trên web hoặc điện thoại (nên dùng trước)
Không phải cài gì. Claude chạy trên máy của Anthropic, đọc repo và trả lời bạn.

1. Nhận lời mời repo trong email hoặc tại [github.com/notifications](https://github.com/notifications).
2. Mở [claude.ai/code](https://claude.ai/code), đăng nhập, bấm kết nối GitHub và đồng ý.
3. **Mở mạng cho Claude lấy giá**, làm một lần: ở màn hình tạo phiên mới, mở bộ chọn môi trường dưới khung chat, rê chuột vào **Default**, bấm biểu tượng cài đặt. Chọn **Network access**, để **Limited**, giữ dấu tích **Allow package managers**, rồi thêm hai dòng này vào **Allowed domains** và lưu:
   ```
   api-finfo.vndirect.com.vn
   services.entrade.com.vn
   ```
4. Quay lại [README](../README.md), bấm nút có tên mình. Khung chat đã có sẵn lệnh và repo, chỉ việc gửi.

Trang hướng dẫn gốc: [bắt đầu trên web](https://code.claude.com/docs/en/web-quickstart), [môi trường và mạng](https://code.claude.com/docs/en/cloud-environments).

### Cách B: ứng dụng trên máy tính (hợp với Hưng và Phương)
Hợp khi bạn hay mở file Excel.

1. Cài [Claude desktop](https://claude.com/download), [Git](https://git-scm.com/downloads) và [Python 3.11 trở lên](https://www.python.org/downloads/) (Windows: nhớ tích *Add python.exe to PATH*).
2. Mở ứng dụng, sang tab **Code**, chọn **Local**, chọn một thư mục trống và nhắn: *"Tải repo quanmikew193/portfolio-management về thư mục này"*.
3. Mở thư mục vừa tải trong tab Code, gõ `/bat-dau`.

### Kiểm tra
Gõ `/bat-dau`. Claude tự thử nguồn giá, hỏi bạn là ai, và cho bạn chấm khẩu vị rủi ro lần đầu. Bốn dấu ✅ là xong.

## 8.2 Mỗi người chỉ cần nhớ một lệnh

| Gõ | Claude làm |
|---|---|
| Quân `/pm` · Linh `/analyst` · Huy `/broker` · Hưng `/data1` · Phương `/data2` | Xem lịch, nói bạn có việc gì hôm nay, và làm cùng bạn từ đầu tới cuối |

Muốn vào thẳng một việc:

| Gõ | Khi | Ra cái gì |
|---|---|---|
| `/loc` | Tìm mã | Cùng bạn đi từng điều kiện trong khung chọn mã |
| `/ho-so FPT 2` | Viết hồ sơ nhịp 2 | `ho-so/nhip-2/FPT.md`, có sẵn số liệu |
| `/dinh-gia FPT 2` | Định giá | File Excel trong `ho-so/dinh-gia/` |
| `/phan-bien FPT 2` | Phản biện | Mục B của hồ sơ |
| `/chia-tien` | Đã chọn mã, cần biết mua bao nhiêu | Số cổ phiếu, VaR, beta, tương quan |
| `/model` | Hưng, Phương dựng model | Backtest, chống overfitting, tự động hóa |
| `/lenh` | Trước và sau khi đặt lệnh | Kiểm tra luật, ghi sổ |
| `/rui-ro` | 14:15 | Tin RỦI RO |
| `/chot-ngay` | 15:30 | Tin KẾT QUẢ, Excel, bảng điều khiển |
| `/hop` | Trước và trong cuộc họp | Chương trình, biên bản |
| `/khau-vi` | Thứ Sáu | Điểm khẩu vị rủi ro |
| `/ghi-ai` | Khi dùng AI cho phần active | Bằng chứng cho 13 điểm |
| `/bao-cao` | Tháng 2 và 3 | Góp ý, chấm theo thang điểm của thầy |
| `/luu` | Xong việc | Đẩy lên repo cho cả nhóm thấy |

## 8.3 Hỏi thế nào để nhận câu trả lời dùng được

| Đừng hỏi | Hãy hỏi | Vì sao |
|---|---|---|
| "FPT có nên mua không?" | "Đưa ba lý do mạnh nhất để KHÔNG mua FPT ngày 6/1, mỗi lý do kèm số và nguồn" | Hỏi có/không thì AI thường chiều theo ý người hỏi |
| "Phân tích VJC" | "Doanh thu quý 4 của VJC phụ thuộc vào ba biến nào? Biến nào đã có số tháng 11?" | Câu hỏi hẹp cho câu trả lời kiểm tra được |
| "Dự báo lãi quý 4" | "Đây là cách của mình: … Tìm chỗ yếu nhất trong cách tính này" | Bạn làm trước, Claude soi sau thì bạn mới giỏi lên |
| "Tin này tốt hay xấu?" | "Tin này đã nằm trong giá chưa? So giá 20 phiên trước và 3 phiên sau tin" | Giá chạy trước tin |
| "Viết giúp mình phần này" | "Đọc bản nháp của mình, chỉ ra ba chỗ thầy sẽ trừ điểm" | Bài phải là của bạn |

**Ba câu nên hỏi ở cuối mọi phân tích**
1. "Con số nào trong câu trả lời này bạn chưa kiểm chứng được?"
2. "Nếu mình nghĩ ngược lại thì lập luận mạnh nhất là gì?"
3. "Điều gì xảy ra thì kết luận này sai?"

## 8.4 Claude hay sai ở đâu

| Lỗi | Cách bắt |
|---|---|
| Nhớ số cũ, hoặc đoán số | Số phải lấy từ `python -m quy` hoặc từ một trang web có link. Không có nguồn thì không dùng |
| Đồng ý quá dễ | Hỏi lại theo hướng ngược. Nếu nó đổi ý ngay thì cả hai câu trả lời đều chưa đáng tin |
| Nhầm đơn vị: tỷ với triệu, nghìn đồng với đồng | So với giá trên bảng điện |
| Tự tin khi thiếu dữ liệu | Hỏi "bạn không biết điều gì về mã này?" |
| Không biết tin mới nhất | Yêu cầu tìm web và ghi ngày của bài |

**Quy tắc hai con số:** trước khi nộp hồ sơ, tự tay kiểm tra ít nhất hai con số quan trọng nhất ở nguồn gốc.

## 8.5 Chính sách dùng AI, để không ai bị trừ điểm

Đề cho phép dùng công cụ AI **để tìm và hỗ trợ quyết định mua cổ phiếu trong danh mục active**, kèm bằng chứng và phản biện. Đề **không nói** về phần danh mục cố định và phần viết báo cáo. Vì vậy, tới khi thầy trả lời:

| Việc | Được | Không |
|---|---|---|
| Phần active | Dùng Claude để lọc, đọc báo cáo, phản biện. Lưu đoạn chat quan trọng bằng `/ghi-ai` | Mua chỉ vì AI bảo mua |
| Phần cố định | Dùng công thức và bộ lọc bằng số; người viết hồ sơ và nhóm bỏ phiếu | Lấy danh sách mã do AI gợi ý |
| Tính toán | Dùng code và Excel trong repo, hiểu và tính lại được | Nộp con số không ai giải thích được |
| Viết báo cáo | Nhờ góp ý, tìm lỗ hổng, chấm thử | Nhờ viết hộ rồi nộp |

**Khai báo thành thật:** repo này và phần mềm trong đó được làm cùng Claude. Báo cáo phải nói điều đó, theo cách thầy yêu cầu.

## 8.6 Lưu việc để cả nhóm thấy

- **Trên web:** Claude làm trên một nhánh riêng rồi đẩy lên. Nếu chỉ đụng vào hồ sơ, họp, bằng chứng, dữ liệu, báo cáo thì GitHub **tự gộp** vào bản chính sau khoảng một phút. Đụng vào luật, code hay tài liệu thì Quân phải duyệt.
- **Trên máy:** gõ `/luu`.
- Mỗi người chỉ sửa **phần của mình** trong hồ sơ. Hai người sửa cùng một đoạn thì phải gộp tay.
- Hỏng thì không sao: GitHub giữ mọi phiên bản. Nhờ Claude "lấy lại bản hôm qua của file này".

## 8.7 Tiết kiệm lượt dùng của gói Pro

- Một việc một phiên chat. Xong việc thì mở phiên mới, đừng kéo dài một phiên cả tuần.
- Dùng lệnh có sẵn thay vì tả lại từ đầu: lệnh đã biết đọc file nào.
- Việc hằng ngày (14:15, 15:30) chỉ tốn vài câu. Để dành lượt cho hồ sơ và phản biện.
- Hết lượt giữa chừng: nhờ bạn khác trong nhóm gõ cùng lệnh, vì mọi thứ nằm trong repo chứ không nằm trong phiên chat của bạn.
