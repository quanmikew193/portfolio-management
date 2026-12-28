# 10. Bằng chứng đứng sau từng con số

Trang này để trả lời câu "số này ở đâu ra?" trong cuộc họp và trong báo cáo. Tất cả phép thử do nhóm chạy cùng Claude ngày 24–27/12/2026, bằng giá đóng cửa điều chỉnh từ VNDirect.

## 10.1 Giới hạn chung, phải nói trước

- **Chỉ gồm mã còn niêm yết hôm nay.** Mã đã hủy niêm yết không có trong dữ liệu, nên kết quả đẹp hơn thực tế.
- **Các lần xảy ra không độc lập.** Khi thị trường sập, hàng chục mã cùng rơi một lúc. Con số "1.410 lần" thật ra chỉ là vài chục giai đoạn.
- **Dùng giá đóng cửa**, không tính được việc nằm sàn không bán được.
- Quá khứ không bảo đảm tương lai. Dùng để **đặt luật và đặt kỳ vọng**, không để hứa.

## 10.2 Ngược số đông

**Từ 28/12 không dùng để chọn mã nữa.** Ba nhịp active đi theo xu hướng tăng ([trang 3](3-loc-co-phieu.md), mục 3.4). Giữ lại làm bằng chứng cho báo cáo.

> **Thử lại chặt hơn, 25/12/2026.** Mua giá mở cửa hôm sau, chờ hai phiên mới bán, tính ngày kẹt sàn, cắt −7%, trừ phí: bộ lọc **chưa thắng**, cả ở 2018–2023 lẫn 2024 tới nay. Bảng đầy đủ: [backtest gần nhất](../ket-qua/backtest-gan-nhat.md). Các số dưới đây đo tín hiệu, trước phí và chưa cắt lỗ, nên đẹp hơn thực tế. Bộ lọc chỉ để thu hẹp danh sách; lợi thế phải tới từ hồ sơ từng mã.

| Phép thử | Kết quả | Dùng để |
|---|---|---|
| 30 mã thanh khoản lớn nhất, đã giảm từ 20% trong 60 phiên, **khi VN-Index thấp hơn đỉnh từ 15%** | Hơn VN-Index sau 20 phiên: 59% số lần, trung bình +3,4 điểm % | Luật của nhịp 2, 3 |
| Cùng nhóm mã, lúc thị trường bình thường | 45% | Đóng bộ lọc khi thị trường hồi |
| Mã hạng thanh khoản 101–250, thị trường yếu | 52% | Chỉ chọn 30 mã lớn |
| Mua mã rơi mạnh nhất, không cần điều kiện nào | 42% | Rơi nhiều không phải lý do |
| Chờ vượt lại trung bình 50 phiên rồi mới mua | 42% | Không dùng đồ thị để loại mã |
| 12 lần VN-Index ở đáy một năm và thấp hơn đỉnh từ 15% (từ 2011) | Sau 22 phiên: 8 lần tăng, trung bình +3,8%, tệ nhất −10,2%. Mua chia nhịp: khoảng +4%, tệ nhất −6,0% | Vì sao vào ba nhịp |

## 10.3 Sóng Tết

| Phép thử | Kết quả |
|---|---|
| Rổ gần 40 mã hưởng lợi Tết, không ngân hàng, đúng khung 28/12–28/1 (quy theo ngày Tết) | Thua VN-Index 8/10 mùa, trung bình −1,4 điểm % |
| Đoạn 13–28/12 | Hơn VN-Index 8/10 mùa: sóng chạy trước ngày nhóm bắt đầu |
| 29 mã chia bốn ngành (đi lại, đồ uống, thực phẩm, bán lẻ), 9 mùa Tết 2018–2026 | 13–28/12: hơn VN-Index 8/9 mùa, trung bình +1,8 điểm %. 28/12–28/1: thua 8/9 mùa, trung bình −1,5. Hai mùa thị trường yếu, 2019 và 2023: −2,1 và −1,2 |
| Năm nay, từ 11/12 tới 25/12/2026 | Bốn ngành trên hơn VN-Index 2,8 tới 4,8 điểm %: sóng đang chạy trước ngày nhóm được mua |
| Nhóm đi lại và ăn uống | Giữ ngang VN-Index tới khoảng 15/1 rồi hụt dần |
| Nghiên cứu độc lập trên VN30, 2012–2024 | [Lợi suất cao hơn tập trung ở vài phiên sát Tết](https://www.mdpi.com/1911-8074/18/8/448). Tết này là 6/2, ngoài khung của nhóm |

## 10.4 Cắt lỗ và mốc dừng

| Phép thử | Kết quả |
|---|---|
| 33.467 lần mua ở điều kiện của nhóm, cắt khi đóng cửa dưới −7% | 38% bị chạm trong 21 phiên; giá bán trung bình −9,0%; 5% tệ nhất −12,5% |
| 5% kịch bản xấu nhất của một mã bị bán quá tay | Không cắt: −19,5%. Có cắt: −11,2% |
| Đúng loại mã nhịp 2: giảm từ 20% khi thị trường yếu, mua thứ Tư, giữ tối đa 15 phiên. 1.237 lệnh trong 97 tuần, 9/2018 tới 3/2026 | 509 lần bị cắt. **Lỗ thật khi cắt trung bình −11,8%**, mức giữa −10,5%; 20% số lần lỗ hơn 15%. Cao hơn mức 9% trong kế hoạch, vì loại mã này hay giảm sàn trước khi kịp bán. |
| Cả kế hoạch, mã bốc thăm, từ 2018, trừ phí của game: có lúc lỗ quá 50 triệu | Thị trường yếu, không cắt lỗ: 9,9% số lần. Có cắt và có mốc dừng: 1,5% tới 3%, tùy cách thử. Tính cả lúc bình thường: 4,3%, tệ nhất −86 triệu |
| 34 mã lớn, 2017 tới 12/2026: mua giá mở cửa, tới cuối phiên đầu tiên được bán (T+2) đã lỗ từ 7% | Mua thứ Ba 2,8% số lần, thứ Tư 3,1%, thứ Năm 5,8%. Lúc thị trường yếu: 4,0%, 4,3% và 8,6%. Phần lớn các tuần thứ Năm vẫn bình thường; khác biệt nằm ở những thứ Hai giảm mạnh |
| Cũng 34 mã đó, giữ tối đa 15 phiên, cắt −7%, trừ phí | Trung bình mua thứ Tư +0,2%, thứ Năm −0,2%. Lúc thị trường yếu: +1,0% và −0,2% |
| Tháng 3/2020 | Một rổ VN30 kiểu của nhóm mất khoảng 27% trong một tháng |

## 10.5 Chạm giá bán trước hay chạm điểm cắt trước

HOSE, mã khớp từ 20 tỷ mỗi phiên, từ 2018, trước phí 0,7%. Bảng đầy đủ: [data/xac-suat.csv](../data/xac-suat.csv).

| Tình huống | Số lần | Sau | Bán ở | Chạm bán trước | Chạm −7% trước | Lãi trung bình |
|---|---|---|---|---|---|---|
| Mọi mã | 33.280 | 10 phiên | +7% | 24% | 22% | +0,14% |
| Khỏe hơn VN-Index 20 phiên (nhịp 1) | 16.501 | 10 phiên | +7% | 26% | 23% | +0,30% |
| Như trên | 16.501 | 10 phiên | +10% | 15% | 23% | +0,35% |
| Thị trường yếu, mã giảm từ 20% (nhịp 2, 3) | 1.410 | 10 phiên | +7% | 47% | 31% | +1,5% |
| Như trên | 1.410 | 15 phiên | +10% | 42% | 39% | +1,7% |
| Như trên | 1.410 | 15 phiên | +14% | 30% | 41% | +2,2% |

**Kết luận dùng trong họp:** luật của nhịp 1 tự nó không có lợi thế sau phí. Luật của nhịp 2 và 3 có một chút trước phí, và mất khi tính đủ ngày kẹt sàn và giá mở cửa (mục 10.2). Phần còn lại phải đến từ hồ sơ.

**Báo cáo quý ra đúng lúc đang giữ.** Thử 60 mã thanh khoản lớn nhất, không ngân hàng và bất động sản, 26 quý từ 7/2020. Mua sáng thứ Tư, giữ tối đa 15 phiên, bán ở +10% hoặc cắt ở −7%. So với các mã khác mua cùng tuần:

| Báo cáo quý ra đúng lúc đang giữ | Số lệnh | Chạm giá bán trước | Chạm điểm cắt trước |
|---|---|---|---|
| Lãi tăng từ 20% so với cùng kỳ | 1.255 | +2,3 điểm %, đúng ở 19 trên 26 quý | −3,1 điểm % |
| Lãi giảm hơn 20% | 695 | Không rõ | +4,0 điểm %, chưa thật chắc |
| Lãi giảm hơn 20%, mã đã giảm từ 15% | 142 | Không rõ | **+12,8 điểm %** |
| Khối ngoại mua ròng, vượt đường trung bình, khối lượng tăng | | Không thấy giúp gì | |

Tin tốt giúp ít, tin xấu hại nhiều. Dòng 142 lệnh là ít dữ liệu, nên coi như lời cảnh báo hơn là con số chính xác.

**Hai mã đi cùng nhau.** 30.160 cặp mã đã giảm từ 10% khi thị trường yếu, từ 2018. Cặp ít liên quan (tương quan dưới 0,20): 23% số lần cùng bị cắt. Cặp đi sát nhau (từ 0,65): 29%. Chọn hai mã khác nhau có đỡ, nhưng chỉ đỡ một chút.

## 10.6 Cả lịch giao dịch, mã bốc thăm

Chạy đúng lịch của nhóm qua 9 mùa Tết, mã chọn ngẫu nhiên trong từng nhóm hợp lệ, trừ phí của game: **trung bình −1,0%**, lãi 4 trên 9 mùa. Nếu dồn cả active vào nhóm Tết: −1,6%.

Bản trước ghi −0,6% và −1,2% vì tính phí thấp hơn phí của game. Chạy lại ngày 27/12 với phí mua 0,3%, bán 0,4% và lịch mua thứ Tư.

## 10.7 Value, quỹ, ngành, CTG

| Phép thử | Kết quả |
|---|---|
| P/E thấp so với P/E cao, 2026 tới 24/12, không ngân hàng (trung vị) | −21% so với −37% (99 mã, chia ba nhóm). Theo quý: value hơn 5/11 lần |
| Như trên, bỏ thêm bất động sản (75 mã) | −21% so với −28%: một nửa khoảng cách là do bất động sản |
| Như trên, chỉ nhóm mã lớn | 30 mã lớn nhất ngoài bất động sản: −20% so với −27%. 30 mã lớn nhất rồi mới bỏ bất động sản, còn 20: −31% so với −25%. Kết quả đảo chiều, mỗi bên 6 tới 10 mã: không đủ để dựa vào |
| Mua 10 mã các quỹ gom nhiều nhất tháng trước | Thua VN-Index 1,1 điểm % sau 20 phiên (20 tháng) |
| Mua ba ngành mạnh nhất tháng trước | Khoảng +1 điểm % tháng sau; khi thị trường giảm sâu thì hết lợi thế |
| Beta cao so với beta thấp khi thị trường yếu | Khi hồi: +10,6 so với +3,6. Khi rơi tiếp: −9,5 so với −4,8 |
| VIC có đi như một mã bất động sản không, 250 phiên tới 25/12/2026 | Tương quan với từng mã trong 15 mã bất động sản khác: trung bình 0,16. Các mã đó với nhau: 0,47. VIC với VHM 0,71 và VRE 0,55, vì cùng nhà. Với phần còn lại của VN-Index: 0,13 |
| Báo cáo quý 4 năm ngoái của 54 mã khớp từ 20 tỷ mỗi phiên | Chỉ 17 mã ra từ 5/1 tới 28/1, trong đó 12 mã trước 27/1. Phần lớn ra khi nhóm đã phải bán (VNDirect, không tính ngân hàng, bất động sản, VIC) |
| Tỷ trọng vốn hóa HOSE, 412 mã, 24/12/2026 | Bất động sản 33,8% (VIC 24,0%, VHM 5,4%), ngân hàng 28,9% |
| Đáy tháng 12 so với đáy tháng 7/2026, giá đóng cửa | CTG −3,3%, BID −16,5%, VCB −18,6%, VN-Index −5,8% |
| Khối ngoại mua ròng, 60 phiên tới 25/12/2026 | CTG +496 tỷ, BID −895 tỷ, VCB −1.917 tỷ. Cả HOSE từ 5/1: −136.500 tỷ |
| CTG, khoảng 14–28/1 | Hơn VN-Index 8/10 năm, trung bình +4,9 điểm %; tệ nhất −11% |

## 10.8 Nguồn dữ liệu

| Dữ liệu | Nguồn |
|---|---|
| Giá, chỉ số tài chính, báo cáo quý, khối ngoại, tự doanh, công bố thông tin | VNDirect, `api-finfo.vndirect.com.vn` |
| Giá trong phiên | Bản mới nhất trong ba nguồn: SSI iBoard (chỉ chạy từ Việt Nam), VNDirect, DNSE. Giá không phải của hôm nay thì `/rui-ro` từ chối kết luận |
| Danh sách VN30 | SSI iBoard, bản lưu ngày 25/12/2026 ở `data/vn30.csv` |
| Danh mục các quỹ | [Digi Invest](https://digiinvest.vn/p/danh-muc-quy/#/cophieu/?ky=2026-11) |
| Lợi suất trái phiếu 10 năm | [4,51%, tuần tới 18/12](https://thoibaotaichinhvietnam.vn/giao-dich-trai-phieu-chinh-phu-tang-gan-60-trong-tuan-ap-cuoi-nam-208827.html); một nguồn khác ghi [4,39%](https://thitruongtaichinhtiente.vn/kho-bac-nha-nuoc-sap-hoan-thanh-ke-hoach-phat-hanh-trai-phieu-chinh-phu-nam-2026-87878.html). Chênh lệch chỉ đổi kỳ vọng một tháng 0,01 điểm % |
| Phần bù rủi ro, phần bù vỡ nợ Việt Nam | [Damodaran](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html), 5/1/2026: 8,13% và 2,56% |

## 10.9 Chưa kiểm chứng được

- Ngày cổ phiếu về trong sàn ảo. [Luật](../data/luat-san-ao.md) ghi 11:30 của phiên thứ hai sau ngày mua, nhưng nhóm chưa nhìn tận mắt. Huy xem lúc 13:05 thứ Tư 30/12.
- HOSE nghỉ 1/1/2027: nhóm chưa thấy thông báo chính thức. Huy kiểm tra.
- [Mã từ HNX chuyển sang HOSE từ 28/12](https://thoibaotaichinhvietnam.vn/hose-cong-bo-quy-dinh-giao-dich-co-phieu-chuyen-san-tu-hnx-208415.html) có được tính là "thuộc VN-Index" theo đề không. Hỏi thầy, hoặc tránh các mã này.
