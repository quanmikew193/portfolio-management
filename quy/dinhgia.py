"""Model định giá một mã: file Excel 5 tờ, số liệu thật điền sẵn, giả định để người viết hồ sơ quyết.

Tờ 1 Số liệu    12 quý gần nhất từ VNDirect
Tờ 2 Quý 4      ba cách dự báo lãi quý 4 + dự báo của công ty chứng khoán
Tờ 3 Giá trị    ba kịch bản EPS × P/E, kiểm tra chéo bằng P/B và công thức lý thuyết
Tờ 4 Kế hoạch   giá mua, cắt, bán, xác suất, lãi kỳ vọng sau phí
Tờ 5 Chất lượng lãi có thật không
"""
import csv
import datetime as dt
import statistics as st

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from . import nguon as ng_
from .kieu import NGAY, PT1, PT2, SO0, SO1, SO2, dau_bang, ghi_chu, o, rong, tieu_de
from .luat import DATA, GOC, LUAT, bang, hom_nay, ng, pt, so
from .ro import rf_nam
from .tinh import beta, loi_suat, phan_vi


def tao(ma, nhip=2):
    ma = ma.upper()
    ma_nganh, ten_nganh = ng_.nganh().get(ma, ("", "chưa rõ"))
    v = ng_.nhieu(lambda f: f[1](), [("gia", lambda: ng_.gia_lich_su(ma)), ("vni", lambda: ng_.gia_lich_su("VNINDEX")), ("pe", lambda: ng_.dinh_gia_lich_su(ma)),
                                     ("pb", lambda: ng_.dinh_gia_lich_su(ma, "PRICE_TO_BOOK")), ("cs", lambda: ng_.chi_so(ma)), ("bc", lambda: ng_.bao_cao_quy(ma))])
    v = {k[0]: x for k, x in v.items()}
    bc, cs, gia = v["bc"], v["cs"], v["gia"][-1]["dong_cua"]
    quy = list(bc)[-12:]
    cp = (cs.get("OUTSTANDING_SHARES") or cs.get("LISTED_SHARES") or (None,))[0]
    if len(quy) < 12 or not cp:
        raise SystemExit(f"{ma}: thiếu báo cáo quý hoặc số cổ phiếu, phải làm model bằng tay từ báo cáo tài chính.")
    pe, pb = [x for _, x in v["pe"]], [x for _, x in v["pb"]]
    chung = {x["ngay"]: x["dieu_chinh"] for x in v["vni"]}
    cap = [(x["dieu_chinh"], chung[x["ngay"]]) for x in v["gia"] if x["ngay"] in chung]
    b = beta(loi_suat([a for a, _ in cap]), loi_suat([c for _, c in cap]))
    n = LUAT["nhip"].get(str(nhip)) or dict(mua=LUAT["lich"]["bat_dau"], ban_muon_nhat=LUAT["lich"]["ket_thuc"])
    wb = Workbook()

    # ---------------- 1 Số liệu
    ws = wb.active
    ws.title = "1 Số liệu"
    tieu_de(ws, f"{ma}: 12 quý gần nhất (tỷ đồng)", f"Ngành {ten_nganh}. Nguồn: báo cáo tài chính hợp nhất qua VNDirect, lấy ngày {hom_nay():%d/%m/%Y}. Chữ xanh nền vàng là số nhập; chữ đen là công thức.")
    dau_bang(ws, 4, 1, ["Quý", "Doanh thu thuần", "Lãi gộp", "Biên lãi gộp", "Lãi trước thuế", "Lãi khác (một lần)", "Lãi công ty mẹ", "Biên lãi ròng", "Doanh thu so cùng kỳ", "Lãi so cùng kỳ", "Ngày ra báo cáo"])
    for i, q in enumerate(quy):
        r, x = 5 + i, bc[q]
        o(ws, (r, 1), f"Q{int(q[5:7]) // 3}/{q[:4]}", dam=True)
        for c, k in ((2, 21001), (3, 23100), (5, 23800), (6, 23900), (7, 23000)):
            o(ws, (r, c), round(x.get(k, 0) / 1e9, 1), SO1, nhap=True)
        o(ws, (r, 4), f'=IF(B{r}=0,"",C{r}/B{r})', PT1)
        o(ws, (r, 8), f'=IF(B{r}=0,"",G{r}/B{r})', PT1)
        for c, k in ((9, "B"), (10, "G")):
            o(ws, (r, c), f'=IF({k}{r - 4}>0,{k}{r}/{k}{r - 4}-1,"năm trước lỗ")' if i >= 4 else "", PT1)
        o(ws, (r, 11), dt.date.fromisoformat(x["ngay_cong_bo"]) if x.get("ngay_cong_bo") else "", NGAY)
    cuoi = 4 + len(quy)  # dòng của quý gần nhất
    rong(ws, [12, 14, 12, 11, 14, 14, 15, 11, 13, 13, 14])
    ws.freeze_panes = "B5"
    ghi_chu(ws, f"A{cuoi + 2}", "Đọc tờ này để trả lời: lãi tăng vì bán được nhiều hơn (doanh thu), vì bán lời hơn (biên), hay vì một khoản một lần (cột F)? Chỉ hai lý do đầu mới lặp lại được ở quý 4.", f"K{cuoi + 3}")
    q3 = quy[-1]
    hop_le = q3.endswith("09-30")
    D = "'1 Số liệu'!"
    dt4, g4 = f"{D}B{cuoi - 3}", f"{D}G{cuoi - 3}"  # quý 4 năm trước

    # ---------------- 2 Quý 4
    ws = wb.create_sheet("2 Quý 4")
    tieu_de(ws, f"{ma}: dự báo lãi công ty mẹ quý 4/{q3[:4]} (tỷ đồng)", "Ba cách độc lập. Lệch nhau nhiều nghĩa là quý 4 khó đoán, phải hạ mức tin.")
    dau_bang(ws, 4, 1, ["Mục", "Giá trị", "Cách tính"], 22)
    dong = [("Lãi quý 4 năm trước", f"={g4}", SO1, False, "Mốc so sánh. Nếu có khoản một lần thì phải trừ ra."),
            ("Lãi 9 tháng năm nay", f"=SUM({D}G{cuoi - 2}:G{cuoi})", SO1, False, "Cộng 3 quý gần nhất"),
            ("Lãi 9 tháng năm trước", f"=SUM({D}G{cuoi - 6}:G{cuoi - 4})", SO1, False, ""),
            ("Tăng trưởng 9 tháng", '=IF(B7>0,B6/B7-1,"")', PT1, False, "Kiểm tra: có quý nào kéo cả năm lên không?"),
            ("Cách 1: giữ đà tăng của 9 tháng", "=IF(AND(ISNUMBER(B8),B5>0),B5*(1+B8),B14)", SO1, False, "Lãi quý 4 năm trước × (1 + tăng trưởng 9 tháng)"),
            ("Quý 4 bằng bao nhiêu phần của 9 tháng, trung bình 2 năm", f'=IFERROR(AVERAGE(B5/B7,{D}G{cuoi - 7}/SUM({D}G{cuoi - 10}:G{cuoi - 8})),"")', PT1, False, "Mùa vụ: quý 4 của công ty này thường nặng hay nhẹ hơn các quý khác"),
            ("Cách 2: theo mùa vụ 2 năm", "=IF(AND(ISNUMBER(B10),B10>0),B6*B10,B14)", SO1, False, "Lãi 9 tháng năm nay × tỷ lệ mùa vụ"),
            ("Tăng trưởng doanh thu 2 quý gần nhất", f"=IF(SUM({D}B{cuoi - 5}:B{cuoi - 4})>0,SUM({D}B{cuoi - 1}:B{cuoi})/SUM({D}B{cuoi - 5}:B{cuoi - 4})-1,0)", PT1, False, ""),
            ("Biên lãi ròng 2 quý gần nhất", f"=IF(SUM({D}B{cuoi - 1}:B{cuoi})>0,SUM({D}G{cuoi - 1}:G{cuoi})/SUM({D}B{cuoi - 1}:B{cuoi}),0)", PT1, False, ""),
            ("Cách 3: doanh thu × biên", f"={dt4}*(1+B12)*B13", SO1, False, "Doanh thu quý 4 năm trước × (1 + tăng trưởng) × biên lãi gần đây"),
            ("Cách 4: dự báo của công ty chứng khoán", None, SO1, True, "ĐIỀN: số tỷ đồng, ghi tên công ty, ngày và link ở cột D. Bỏ trống nếu không tìm thấy"),
            ("Chênh lệch giữa các cách", "=IFERROR((MAX(B9,B11,B14,B15)-MIN(B9,B11,B14,B15))/ABS(B17),\"\")", PT1, False, "Trên 30%: quý 4 rất khó đoán, giảm mức tin hoặc bỏ mã"),
            ("Mức trung bình các cách", "=AVERAGE(B9,B11,B14,B15)", SO1, False, "Cả bốn cách, bỏ qua cách 4 nếu để trống")]
    for i, (a, f, d, nh, g) in enumerate(dong):
        r = 5 + i
        o(ws, (r, 1), a, dam=a.startswith(("Cách", "Mức")))
        o(ws, (r, 2), f, d, nhap=nh)
        o(ws, (r, 3), g, canh="left")
    dau_bang(ws, 19, 1, ["Kịch bản", "Lãi quý 4", "Hệ số (ĐIỀN)", "Lý do của hệ số (ĐIỀN, bắt buộc)"], 22)
    for i, (t, h, l) in enumerate((("Xấu", 0.85, "Điều gì khiến quý 4 thấp hơn 15%?"), ("Cơ sở", 1.0, "Vì sao tin mức trung bình?"), ("Tốt", 1.15, "Điều gì khiến quý 4 cao hơn 15%?"))):
        r = 20 + i
        o(ws, (r, 1), t, dam=True)
        o(ws, (r, 2), f"=$B$17*C{r}", SO1)
        o(ws, (r, 3), h, SO2, nhap=True)
        o(ws, (r, 4), l, nhap=True)
    if not hop_le:
        ghi_chu(ws, "A24", f"⚠️ Quý gần nhất là {q3}, không phải quý 3. Sửa lại các dòng tham chiếu trước khi dùng.", "D24")
    rong(ws, [40, 16, 60, 60])

    # ---------------- 3 Giá trị
    ws = wb.create_sheet("3 Giá trị")
    tieu_de(ws, f"{ma}: đáng giá bao nhiêu", "Giá trị trả lời câu 'có đáng mua không'. Tờ 4 mới trả lời câu 'kịp lời trong vài tuần không'.")
    dau_bang(ws, 4, 1, ["Đầu vào", "Giá trị", "Ghi chú"], 22)
    vao = [("Giá hiện tại (đồng)", gia, SO0, f"Đóng cửa {v['gia'][-1]['ngay']}"), ("Số cổ phiếu lưu hành (triệu)", round(cp / 1e6, 2), SO1, "VNDirect; đối chiếu báo cáo gần nhất"),
           ("P/E hiện tại", round(pe[-1], 2) if pe else None, SO2, "Giá chia lãi 4 quý gần nhất"), ("P/E mức thấp 3 năm (25%)", round(phan_vi(pe, .25), 2) if pe else None, SO2, "Một phần tư số phiên rẻ hơn mức này"),
           ("P/E giữa 3 năm", round(st.median(pe), 2) if pe else None, SO2, "Không dùng trung bình: vài quý lãi mỏng làm P/E vọt lên hàng trăm"), ("P/B hiện tại", round(pb[-1], 2) if pb else None, SO2, ""),
           ("P/B giữa 3 năm", round(st.median(pb), 2) if pb else None, SO2, ""), ("Beta từ đầu 2024", round(b, 3), SO2, "So với VN-Index")]
    for i, (a, x, d, g) in enumerate(vao):
        r = 5 + i
        o(ws, (r, 1), a)
        o(ws, (r, 2), x, d, nhap=True)
        o(ws, (r, 3), g, canh="left")
    o(ws, (13, 1), "Chiết khấu so với P/E giữa (ĐIỀN)")
    o(ws, (13, 2), 0.25, PT1, nhap=True)
    o(ws, (13, 3), "Lãi suất cao và thị trường yếu nên chưa trả lại mức giữa. 25% là mặc định, sửa phải có lý do", canh="left")
    dau_bang(ws, 16, 1, ["Kịch bản", "Lãi quý 4 (tỷ)", "Lãi 4 quý (tỷ)", "EPS 4 quý (đồng)", "P/E áp dụng", "Giá trị hợp lý (đồng)", "So với giá hiện tại"])
    for i, (t, f) in enumerate((("Xấu", "=MIN(B7,B8)"), ("Cơ sở", "=MAX(MIN(B7,B8),B9*(1-B13))"), ("Tốt", "=MAX(B9,E18)"))):
        r = 17 + i
        o(ws, (r, 1), t, dam=True)
        o(ws, (r, 2), f"='2 Quý 4'!B{20 + i}", SO1)
        o(ws, (r, 3), f"='2 Quý 4'!$B$6+B{r}", SO1)
        o(ws, (r, 4), f"=C{r}*1000/$B$6", SO0)
        o(ws, (r, 5), f, SO2)
        o(ws, (r, 6), f"=D{r}*E{r}", SO0, dam=True)
        o(ws, (r, 7), f"=F{r}/$B$5-1", PT1, dam=True)
    ghi_chu(ws, "A20", "Xấu: thị trường không trả cao hơn hôm nay. Cơ sở: P/E giữa trừ chiết khấu. Tốt: P/E về mức giữa 3 năm.", "G20")
    dau_bang(ws, 22, 1, ["Kiểm tra chéo", "Giá trị", "Cách tính"], 22)
    bv = (cs.get("BVPS_CR") or cs.get("BVPS_AQ") or (None,))[0]
    ktc = [("Giá trị sổ sách mỗi cổ phiếu (đồng)", "=IF(B10>0,B5/B10,\"\")", SO0, False, "Giá chia P/B, để cùng cơ sở với P/B của VNDirect"),
           ("Giá theo P/B giữa 3 năm, trừ chiết khấu", '=IF(B23="","",B23*B11*(1-B13))', SO0, False, "Hàng chu kỳ (dầu, thép, hóa chất) và chứng khoán: tin dòng này hơn P/E"),
           ("Lợi suất nhà đầu tư đòi hỏi (CAPM)", f"={rf_nam():.4f}+B12*{LUAT['capm']['phan_bu_rui_ro']}", PT1, False, "Rf + beta × phần bù rủi ro, lấy từ luat.toml"),
           ("Tăng trưởng dài hạn (ĐIỀN)", 0.05, PT1, True, "Không cao hơn tăng trưởng kinh tế danh nghĩa"),
           ("Tỷ lệ lãi chia cổ tức dài hạn (ĐIỀN)", 0.5, PT1, True, "Công ty chín muồi thường 40–70%"),
           ("P/E lý thuyết", '=IF(B25>B26,B27*(1+B26)/(B25-B26),"")', SO1, False, "Tỷ lệ chia × (1 + g) ÷ (r − g). Lãi suất tăng làm r tăng, P/E đáng trả giảm: đây là lý do nhóm chọn value")]
    for i, (a, f, d, nh, g) in enumerate(ktc):
        r = 23 + i
        o(ws, (r, 1), a)
        o(ws, (r, 2), f, d, nhap=nh)
        o(ws, (r, 3), g, canh="left")
    dau_bang(ws, 31, 1, ["Giá trị theo P/E và lãi quý 4", *[None] * 5], 22)
    o(ws, (32, 1), "P/E ↓   Lãi quý 4 so với cơ sở →", dam=True)
    for j, d in enumerate((-0.3, -0.15, 0, 0.15, 0.3)):
        o(ws, (32, 2 + j), d, PT1, dam=True)
    for i, h in enumerate((0.7, 0.85, 1, 1.15, 1.3)):
        r = 33 + i
        o(ws, (r, 1), f"=$E$18*{h}", SO1, dam=True)
        for j in range(5):
            c = "BCDEF"[j]
            o(ws, (r, 2 + j), f"=('2 Quý 4'!$B$6+'2 Quý 4'!$B$21*(1+{c}$32))*1000/$B$6*$A{r}", SO0)
    ws.conditional_formatting.add("B33:F37", CellIsRule(operator="lessThan", formula=["$B$5"], font=Font(color="B3261E")))
    ghi_chu(ws, "A38", "Chữ đỏ: ô mà cổ phiếu đáng giá thấp hơn giá hiện tại. Càng nhiều ô đỏ, biên an toàn càng mỏng.", "G38")
    rong(ws, [44, 16, 22, 17, 14, 22, 18])

    # ---------------- 4 Kế hoạch
    ws = wb.create_sheet("4 Kế hoạch")
    tieu_de(ws, f"{ma}: kế hoạch lệnh nhịp {nhip}", f"Mua {n['mua']:%d/%m/%Y}, bán muộn nhất {n['ban_muon_nhat']:%d/%m/%Y}.")
    with open(DATA / "xac-suat.csv", encoding="utf-8") as f:
        xs = list(csv.DictReader(f))
    dau_bang(ws, 4, 1, ["Mục", "Giá trị", "Ghi chú"], 22)
    th = xs[6]["tinh_huong"] if nhip == 1 else xs[12]["tinh_huong"]
    ke = [("Giá mua cao nhất (ĐIỀN)", gia, SO0, True, "Trên giá này thì không đuổi"), ("Điểm cắt lỗ", f"=ROUND(B5*(1-{LUAT['rui_ro']['cat_lo']}),-1)", SO0, False, "−7%, theo luat.toml"),
          ("Giá bán mục tiêu (ĐIỀN)", f"=ROUND(MIN(B5*1.1,'3 Giá trị'!F18),-1)", SO0, True, "Mặc định +10%, không vượt giá trị hợp lý. Sửa theo sự kiện và mức giá từng bị bán xuống"),
          ("Lãi nếu tới mục tiêu", "=B7/B5-1", PT1, False, "Cần từ +7%"), ("Tình huống tương tự trong quá khứ", th, None, True, "Chọn trong danh sách"),
          ("Số phiên nắm giữ", 10 if nhip != 2 else 15, "0", True, "10 (nhịp 1, 3) hoặc 15 (nhịp 2)"), ("Mức bán gần nhất có thống kê", "=IF(B8<0.085,0.07,IF(B8<0.12,0.1,0.14))", PT1, False, "7%, 10% hoặc 14%"),
          ("Quá khứ: chạm giá bán trước", "=SUMIFS($K:$K,$G:$G,$B$9,$H:$H,$B$10,$I:$I,$B$11)", PT1, False, "Xác suất cơ sở, giá đóng cửa HOSE từ 2018"),
          ("Quá khứ: chạm điểm cắt trước", "=SUMIFS($L:$L,$G:$G,$B$9,$H:$H,$B$10,$I:$I,$B$11)", PT1, False, ""),
          ("Bạn tin: chạm giá bán trước (ĐIỀN)", "=B12", PT1, True, "Khác quá khứ thì viết lý do vào hồ sơ. Cao hơn quá 15 điểm % phải có bằng chứng mạnh"),
          ("Bạn tin: chạm điểm cắt trước (ĐIỀN)", "=B13", PT1, True, ""), ("Hết hạn mà chưa chạm gì: lãi giả định", 0, PT1, True, "Để 0% cho thận trọng"),
          ("Phí mua và bán", f"={LUAT['phi']['mua'] + LUAT['phi']['ban']}", PT2, False, f"Mua {pt(LUAT['phi']['mua'], 1, False)}, bán {pt(LUAT['phi']['ban'], 1, False)} gồm thuế, theo Luật chơi của Vietstock"),
          ("Lãi kỳ vọng sau phí", "=B14*B8+B15*(-0.09)+(1-B14-B15)*B16-B17", PT2, False, "Khi cắt tính lỗ 9% (đo thực tế trên 33.467 lần chạm), không phải 7%"),
          ("Được bao nhiêu khi đúng, trên mất khi sai", "=B8/0.09", SO2, False, "Nên trên 1"), ("Số tiền (đồng)", LUAT["von"]["moi_ma_active"], SO0, True, "Mỗi mã active"),
          ("Số cổ phiếu", "=FLOOR(B20/(1+0.003)/B5,100)", SO0, False, "Làm tròn xuống lô 100"), ("Mất bao nhiêu nếu bị cắt (đồng)", "=B21*B5*0.09", SO0, False, "Ngân sách mỗi mã 4,5 triệu")]
    for i, (a, f, d, nh, g) in enumerate(ke):
        r = 5 + i
        o(ws, (r, 1), a, dam="kỳ vọng" in a)
        o(ws, (r, 2), f, d, nhap=nh, dam="kỳ vọng" in a)
        o(ws, (r, 3), g, canh="left")
    dau_bang(ws, 25, 1, ["Năm điều kiện để được mang ra họp", "Đạt?", ""], 22)
    dk = [("Lãi kỳ vọng sau phí dương", "=IF(B18>0,\"ĐẠT\",\"TRƯỢT\")"), ("Giá bán cao hơn giá mua ít nhất 7%", "=IF(B8>=0.07,\"ĐẠT\",\"TRƯỢT\")"),
          ("Giá trị cơ sở cao hơn giá bán mục tiêu", "=IF('3 Giá trị'!F18>=B7,\"ĐẠT\",\"TRƯỢT\")"), ("Kịch bản xấu không thấp hơn điểm cắt", "=IF('3 Giá trị'!F17>=B6,\"ĐẠT\",\"TRƯỢT\")"),
          ("Các cách dự báo quý 4 lệch nhau dưới 30%", "=IF(AND(ISNUMBER('2 Quý 4'!B16),'2 Quý 4'!B16<0.3),\"ĐẠT\",\"TRƯỢT\")")]
    for i, (a, f) in enumerate(dk):
        o(ws, (26 + i, 1), a)
        o(ws, (26 + i, 2), f, canh="center", dam=True)
    ws.conditional_formatting.add("B26:B30", CellIsRule(operator="equal", formula=['"ĐẠT"'], font=Font(color="1F7A4D", bold=True)))
    ws.conditional_formatting.add("B26:B30", CellIsRule(operator="equal", formula=['"TRƯỢT"'], font=Font(color="B3261E", bold=True)))
    ghi_chu(ws, "A32", "Trượt một điều kiện chưa phải là loại, nhưng người viết phải nói trước điều đó trong cuộc họp, không đợi người phản biện tìm ra.", "C33")
    dau_bang(ws, 4, 7, ["Tình huống (HOSE, từ 2018)", "Số phiên", "Mức bán", "Số lần", "Chạm bán trước", "Chạm cắt −7% trước", "Hết hạn", "Lãi trung bình"])
    for i, x in enumerate(xs):
        r = 5 + i
        for j, (k, d) in enumerate((("tinh_huong", None), ("so_phien", "0"), ("muc_ban", PT1), ("so_mau", SO0), ("cham_ban_truoc", PT1), ("cham_cat_truoc", PT1), ("het_han", PT1), ("lai_trung_binh", PT2))):
            o(ws, (r, 7 + j), x[k] if j == 0 else float(x[k]), d)
    for i, j in enumerate((0, 6, 12)):
        o(ws, (5 + i, 16), xs[j]["tinh_huong"])
    chon = DataValidation(type="list", formula1="=$P$5:$P$7", allow_blank=False)
    ws.add_data_validation(chon)
    chon.add("B9")
    ws.column_dimensions["P"].hidden = True
    rong(ws, [44, 18, 52, 3, 3, 3, 52, 9, 9, 9, 11, 12, 10, 11])

    # ---------------- 5 Chất lượng
    ws = wb.create_sheet("5 Chất lượng")
    tieu_de(ws, f"{ma}: lãi có thật không", "Câu hỏi của người phản biện. Số tính bằng tỷ đồng.")
    a, b4 = bc[quy[-1]], bc.get(quy[-5], {})
    ty = lambda x, k: round(x.get(k, 0) / 1e9, 1)
    dau_bang(ws, 4, 1, ["Mục", f"Q{int(q3[5:7]) // 3}/{q3[:4]}", "Cùng kỳ năm trước", "Thay đổi", "Hỏi gì"], 22)
    for i, (t, k, h) in enumerate((("Tiền và đầu tư ngắn hạn", None, "Đủ trả nợ ngắn hạn không?"), ("Phải thu ngắn hạn", 11300, "Tăng nhanh hơn doanh thu: bán chịu nhiều hơn?"), ("Hàng tồn kho", 11400, "Tăng nhanh hơn doanh thu: hàng ế hay tích trữ trước Tết?"),
                                   ("Nợ phải trả", 13000, ""), ("Vốn chủ sở hữu", 14000, ""), ("Doanh thu quý", 21001, ""))):
        r = 5 + i
        o(ws, (r, 1), t)
        for c, x in ((2, a), (3, b4)):
            o(ws, (r, c), ty(x, 11100) + ty(x, 11200) if k is None else ty(x, k), SO1, nhap=True)
        o(ws, (r, 4), f'=IF(C{r}>0,B{r}/C{r}-1,"")', PT1)
        o(ws, (r, 5), h, canh="left")
    bon = quy[-4:]
    o(ws, (13, 1), "Dòng tiền kinh doanh 9 tháng")
    o(ws, (13, 2), (cs.get("CFO_YD") or (0,))[0] / 1e9, SO1, nhap=True)
    o(ws, (14, 1), "Lãi công ty mẹ 9 tháng")
    o(ws, (14, 2), "='2 Quý 4'!B6", SO1)
    o(ws, (15, 1), "Tiền thu về trên mỗi đồng lãi", dam=True)
    o(ws, (15, 2), '=IF(B14>0,B13/B14,"")', SO2, dam=True)
    o(ws, (15, 5), "Dưới 0,8 nhiều quý liền: lãi trên giấy. Tìm hiểu phải thu và tồn kho", canh="left")
    o(ws, (16, 1), "Lãi khác trên lãi trước thuế, 4 quý", dam=True)
    o(ws, (16, 2), f"=IF(SUM({D}E{cuoi - 3}:E{cuoi})>0,SUM({D}F{cuoi - 3}:F{cuoi})/SUM({D}E{cuoi - 3}:E{cuoi}),\"\")", PT1, dam=True)
    o(ws, (16, 5), "Trên 15%: lãi nhờ khoản một lần, đừng nhân lên cho quý 4", canh="left")
    o(ws, (17, 1), "Nợ vay trừ tiền mặt, trên vốn chủ", dam=True)
    o(ws, (17, 2), -(cs.get("NET_CASH_TO_EQUITY_AQ") or (0,))[0], SO2, nhap=True)
    o(ws, (17, 5), "Âm là tiền nhiều hơn nợ. Trên 1 là trượt tiêu chí của nhóm", canh="left")
    rong(ws, [40, 16, 20, 14, 62])

    if nhip == 0:  # mã cố định không có giá bán và điểm cắt
        del wb["4 Kế hoạch"]
        wb["5 Chất lượng"].title = "4 Chất lượng"
    ra = GOC / "ho-so" / "dinh-gia" / f"{ma}-{'co-dinh' if nhip == 0 else f'nhip-{nhip}'}.xlsx"
    ra.parent.mkdir(parents=True, exist_ok=True)
    wb.save(ra)
    return ra, _tom_tat(ma, nhip, bc, quy, cp, gia, pe, pb, xs, th, b, ra)


def _tom_tat(ma, nhip, bc, quy, cp, gia, pe, pb, xs, th, b, tep):
    """Tính lại bằng Python đúng các công thức trong Excel, để đọc nhanh và để đối chiếu."""
    L = lambda k, c=23000: bc[quy[k]].get(c, 0) / 1e9
    q4, n9, t9 = L(-4), sum(L(k) for k in (-3, -2, -1)), sum(L(k) for k in (-7, -6, -5))
    t9b = sum(L(k) for k in (-11, -10, -9))
    dt = lambda ks: sum(L(k, 21001) for k in ks)
    c3 = L(-4, 21001) * (dt((-2, -1)) / dt((-6, -5)) if dt((-6, -5)) > 0 else 1) * ((L(-2) + L(-1)) / dt((-2, -1)))
    c1 = q4 * n9 / t9 if t9 > 0 and q4 > 0 else c3
    mua = (q4 / t9 + L(-8) / t9b) / 2 if t9 and t9b else 0
    c2 = n9 * mua if mua > 0 else c3
    tb = (c1 + c2 + c3) / 3
    lech = (max(c1, c2, c3) - min(c1, c2, c3)) / abs(tb)
    p25, giua = phan_vi(pe, .25), st.median(pe)
    kq, ep = [], {}
    for ten, h in (("Xấu", .85), ("Cơ sở", 1.0), ("Tốt", 1.15)):
        eps = (n9 + tb * h) * 1e9 / cp
        ep[ten] = min(pe[-1], p25) if ten == "Xấu" else max(min(pe[-1], p25), giua * .75) if ten == "Cơ sở" else max(giua, ep["Cơ sở"])
        kq.append([ten, so(tb * h), so(eps), so(ep[ten], 1), so(eps * ep[ten]), pt(eps * ep[ten] / gia - 1, 0)])
    fv = {r[0]: (n9 + tb * h) * 1e9 / cp * ep[r[0]] for r, h in zip(kq, (.85, 1, 1.15))}
    cat, ban, phien = round(gia * (1 - LUAT["rui_ro"]["cat_lo"]) / 10) * 10, round(min(gia * 1.1, fv["Cơ sở"]) / 10) * 10, 15 if nhip == 2 else 10
    lai = ban / gia - 1
    muc = .07 if lai < .085 else .1 if lai < .12 else .14
    x = next(y for y in xs if y["tinh_huong"] == th and int(y["so_phien"]) == phien and float(y["muc_ban"]) == muc)
    pa, pc = float(x["cham_ban_truoc"]), float(x["cham_cat_truoc"])
    ev = pa * lai - pc * .09 - LUAT["phi"]["mua"] - LUAT["phi"]["ban"]
    dau = lambda ok: "✅" if ok else "❌"
    dk = [(ev > 0, f"lãi kỳ vọng sau phí dương: {pt(ev, 2)}, nếu chỉ dựa vào xác suất quá khứ"), (lai >= .07, f"giá bán cao hơn giá mua ít nhất 7%: {pt(lai)}"),
          (fv["Cơ sở"] >= ban, "giá trị cơ sở cao hơn giá bán"), (fv["Xấu"] >= cat, f"kịch bản xấu không thấp hơn điểm cắt: {so(fv['Xấu'])} so với {so(cat)}"), (lech < .3, f"các cách dự báo quý 4 lệch dưới 30%: lệch {pt(lech, 0, False)}")]
    dau_ra = f"""# Định giá nháp {ma}, {'cố định' if nhip == 0 else f'nhịp {nhip}'}

File Excel: `{tep.relative_to(GOC).as_posix()}`. Mọi số dưới đây là **mặc định của máy**, người viết hồ sơ phải sửa các ô vàng rồi mới dùng.

## Lãi quý 4 (tỷ đồng)
{bang(['Cách', 'Kết quả'], [['1. Giữ đà tăng 9 tháng (' + pt(n9 / t9 - 1 if t9 > 0 else None, 0) + ')', so(c1)], ['2. Theo mùa vụ 2 năm', so(c2)], ['3. Doanh thu × biên lãi gần đây', so(c3)], ['Quý 4 năm trước để so', so(q4)], ['**Trung bình**', f'**{so(tb)}**']])}

## Giá trị hợp lý (giá hiện tại {so(gia)}, P/E {so(pe[-1], 1)}, P/E giữa 3 năm {so(giua, 1)}, P/B {so(pb[-1], 1)} so với giữa {so(st.median(pb), 1)})
{bang(['Kịch bản', 'Lãi quý 4', 'EPS 4 quý', 'P/E áp dụng', 'Giá trị', 'So với giá'], kq)}
"""
    ke = f"""
## Kế hoạch lệnh mặc định
Mua tới {so(gia)}, cắt {so(cat)}, bán {so(ban)}. Trong {so(int(x['so_mau']))} lần tương tự từ 2018, sau {phien} phiên: {pt(pa, 0, False)} chạm giá bán trước, {pt(pc, 0, False)} chạm điểm cắt trước.

{chr(10).join('- ' + dau(a) + ' ' + t for a, t in dk)}
"""
    if nhip == 0:
        ke = f"\nMã cố định không có giá bán và điểm cắt. Kịch bản xấu {pt(fv['Xấu'] / gia - 1, 0)}; các cách dự báo quý 4 lệch nhau {pt(lech, 0, False)}.\n"
    return dau_ra + ke + """
Việc còn lại của người viết hồ sơ: tìm dự báo quý 4 của công ty chứng khoán (ô B15 tờ 2), viết lý do cho từng hệ số, sửa chiết khấu P/E, và nói rõ vì sao xác suất của mình khác quá khứ."""
