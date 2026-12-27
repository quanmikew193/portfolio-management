"""Dựng model/danh-muc-500tr.xlsx từ dữ liệu trong repo. Mọi kết quả trong file là công thức Excel sống.

Không gõ tay vào file này: sửa ở luat.toml và data/*.csv rồi chạy lại. Tới 31/1 mới khóa thành bản nộp.
"""
import csv
import datetime as dt

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as cot
from openpyxl.workbook.defined_name import DefinedName

from . import nguon as ng_
from .danhmuc import doc_gia_tri, doc_lenh, goc_vnindex, vi_the
from .kieu import NGAY, PT1, PT2, SO0, SO1, SO2, dau_bang, ghi_chu, o, rong, tieu_de
from .luat import DATA, GOC, LUAT, cac_phien, hom_nay, pt
from .ro import rf_nam

TEP = GOC / "model" / "danh-muc-500tr.xlsx"
UNG_VIEN = ["BSR", "FPT", "GAS", "GVR", "HPG", "MCH", "MSN", "MWG", "SAB", "SSI", "VJC", "VNM"]
VI_DU = {"BSR": 2000, "FPT": 800, "GAS": 500, "GVR": 1500, "HPG": 2100}  # 5 mã đầu bảng chữ cái qua bộ lọc, chỉ để công thức có số
TOI_DA = 8


def _csv(ten):
    t = DATA / ten
    if not t.exists():
        return []
    with open(t, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def tao(tep=None):
    tep = tep or TEP
    lenh = doc_lenh()
    vt = vi_the(lenh)
    cd = {k[2]: v for k, v in vt.items() if k[0] == "co-dinh"}
    vi_du = not cd
    if vi_du:
        gia_vd = {m: ng_.doc_gia(m)[-1]["dong_cua"] for m in VI_DU}
        cd = {m: dict(sl=s, gia_mua=gia_vd[m], von=s * gia_vd[m] * (1 + LUAT["phi"]["mua"])) for m, s in VI_DU.items()}
    mas = sorted(set(UNG_VIEN) | {k[2] for k in vt} | set(cd))
    ngay, g = ng_.khop_ngay(mas, LUAT["loc"]["gia_tu"])
    n = len(ngay)
    nganh = ng_.nganh()
    wb = Workbook()
    C, R, V = LUAT["capm"], LUAT["rui_ro"], LUAT["von"]

    # ------------------------------------------------ 0
    ws = wb.active
    ws.title = "0 Đọc trước"
    tieu_de(ws, "Danh mục 500 triệu: model tính toán (Portfolio model)", f"Dựng tự động ngày {hom_nay():%d/%m/%Y} từ dữ liệu trong repo. Chữ xanh nền vàng = số nhập. Chữ đen = công thức.")
    ghi = [("Tờ", "Trả lời câu hỏi nào", "Phục vụ phần nào của đề"),
           ("1 Luật", "Nhóm chơi theo con số nào?", "Risk appetite, trading philosophy"), ("2 Giá, 3 Lợi suất", "Dữ liệu ngày từ 2/1/2024, đã điều chỉnh cổ tức và chia tách", "Risk identification (dữ liệu VaR)"),
           ("4 Cố định", "Năm mã VN30, tỷ trọng, beta, kỳ vọng CAPM từng mã và cả rổ", "Portfolio construction"), ("5 VaR", "Một ngày xấu mất bao nhiêu? VaR lịch sử 99%", "Risk identification"),
           ("6 Lệnh, 7 Vị thế", "Đã mua bán gì, lãi lỗ từng mã", "Bằng chứng giao dịch"), ("8 Giá trị", "Quỹ đi thế nào so với VN-Index, đã dùng bao nhiêu ngân sách lỗ", "Kết quả, risk identification"),
           ("9 CAPM và thực tế", "Kỳ vọng so với thực tế, phần nào do thị trường, phần nào do chọn mã", "CAPM expected vs actual"), ("10 Kịch bản", "Thị trường giảm bao nhiêu thì vỡ trần lỗ 50 triệu?", "Systematic, unsystematic risk"),
           ("11 Khẩu vị", "Khẩu vị rủi ro của nhóm đổi ra sao theo tuần?", "Risk appetite"), ("12 Quyết định, 13 Đóng góp", "Ai quyết gì, ai làm gì", "Peer review"), ("14 Nguồn", "Số liệu lấy ở đâu, ngày nào", "Referencing")]
    dau_bang(ws, 4, 1, ghi[0], 22)
    for i, d in enumerate(ghi[1:]):
        for j, x in enumerate(d):
            o(ws, (5 + i, 1 + j), x, dam=j == 0, canh="left")
    if vi_du:
        ws["A18"] = "⚠️ ĐANG LÀ VÍ DỤ: tờ 4 dùng 5 mã đầu bảng chữ cái qua bộ lọc để công thức có số. Đây không phải danh mục của nhóm. Khi data/lenh.csv có lệnh cố định thật, file tự đổi."
        ws["A18"].font = Font(name="Calibri", bold=True, color="B3261E", size=11)
    rong(ws, [30, 70, 46])

    # ------------------------------------------------ 1
    ws = wb.create_sheet("1 Luật")
    tieu_de(ws, "Luật và giả định (Rules and assumptions)", "Đọc từ luat.toml. Đổi số ở đó rồi dựng lại file.")
    dau_bang(ws, 4, 1, ["Mục", "Giá trị", "Ghi chú"], 22)
    ds = [("Vốn ban đầu (Initial capital)", "Von", V["tong"], SO0, "Đề bài"), ("Trần danh mục cố định (Initial portfolio cap)", "Von_co_dinh", V["co_dinh"], SO0, "Gồm phí"), ("Phần active (Active capital)", "Von_active", V["active"], SO0, "Ba nhịp, mỗi nhịp 100 triệu"),
          ("Lỗ tối đa (Maximum loss)", "Lo_toi_da", R["lo_toi_da"], SO0, "10% vốn"), ("Cầu dao (Circuit breaker)", "Cau_dao", R["cau_dao"], SO0, "Lỗ tới đây thì bán hết active"), ("Cắt lỗ mỗi mã active (Stop-loss)", "Cat_lo", R["cat_lo"], PT1, ""),
          ("Lỗ thực tế khi cắt (Realised loss at stop)", "Lo_cat_thuc", 0.09, PT1, "Đo trên 33.467 lần chạm −7% từ 2018, gồm trượt giá"), ("Xác suất VaR (VaR tail)", "p_VaR", R["var_xac_suat"], PT1, "99%, một ngày, theo đề"),
          ("Lợi suất trái phiếu 10 năm (10-year government bond yield)", "Loi_suat_TP", C["loi_suat_10_nam"], PT2, f"{C['ngay_loi_suat']:%d/%m/%Y}: {C['nguon_loi_suat']}"), ("Phần bù vỡ nợ quốc gia (Country default spread)", "Chenh_vo_no", C["chenh_vo_no"], PT2, C["nguon_phan_bu"]),
          ("Lãi suất phi rủi ro Rf (Risk-free rate)", "Rf", "=Loi_suat_TP-Chenh_vo_no", PT2, "Trừ phần bù vỡ nợ, vì phần bù rủi ro Việt Nam bên dưới đã tính rủi ro quốc gia"), ("Phần bù rủi ro thị trường (Equity risk premium)", "ERP", C["phan_bu_rui_ro"], PT2, C["nguon_phan_bu"]),
          ("Lợi nhuận thị trường kỳ vọng E(Rm)", "E_Rm", "=Rf+ERP", PT2, "Một năm"), ("Số ngày nắm giữ (Holding days)", "So_ngay", C["so_ngay"], "0", "28/12/2026 tới 28/1/2027"), ("Phí mua (Buying fee)", "Phi", LUAT["phi"]["mua"], PT2, f"Theo Luật chơi của Vietstock. Phí bán {pt(LUAT['phi']['ban'], 1, False)}, đã gồm thuế")]
    for i, (a, ten, x, d, gc) in enumerate(ds):
        r = 5 + i
        o(ws, (r, 1), a)
        o(ws, (r, 2), x, d, nhap=not str(x).startswith("="))
        o(ws, (r, 3), gc, canh="left")
        wb.defined_names[ten] = DefinedName(ten, attr_text=f"'1 Luật'!$B${r}")
    rong(ws, [58, 16, 100])

    # ------------------------------------------------ 2, 3
    ws2, ws3 = wb.create_sheet("2 Giá"), wb.create_sheet("3 Lợi suất")
    tieu_de(ws2, "Giá đóng cửa điều chỉnh (Adjusted close, VND)", "Nguồn VNDirect. Phiên thiếu dữ liệu giữ giá phiên trước.")
    tieu_de(ws3, "Lợi suất ngày (Daily returns)", "Giá hôm nay ÷ giá hôm trước − 1")
    cs = ["VNINDEX"] + mas
    for w in (ws2, ws3):
        dau_bang(w, 4, 1, ["Ngày"] + cs, 20)
        w.freeze_panes = "B5"
        w.column_dimensions["A"].width = 12
    for i, d in enumerate(ngay):
        r = 5 + i
        ws2.cell(r, 1, dt.date.fromisoformat(d)).number_format = NGAY
        for j, m in enumerate(cs):
            ws2.cell(r, 2 + j, g[m][i]).number_format = "#,##0.00" if j == 0 else "#,##0"
        if i:
            ws3.cell(r, 1, f"='2 Giá'!A{r}").number_format = NGAY
            for j in range(len(cs)):
                k = cot(2 + j)
                ws3.cell(r, 2 + j, f"='2 Giá'!{k}{r}/'2 Giá'!{k}{r - 1}-1").number_format = "0.00%"
    dau, cuoi, ck = 6, 4 + n, cot(1 + len(cs))
    vung = f"'3 Lợi suất'!$B${dau}:${ck}${cuoi}"
    thi = f"'3 Lợi suất'!$B${dau}:$B${cuoi}"

    # ------------------------------------------------ 4
    ws = wb.create_sheet("4 Cố định")
    tieu_de(ws, "Danh mục cố định (Initial portfolio, fixed)" + (" — VÍ DỤ, KHÔNG PHẢI DANH MỤC NHÓM" if vi_du else ""), "Gõ mã, số cổ phiếu, giá mua vào ba cột vàng: mọi con số còn lại và tờ VaR tự tính.")
    dau_bang(ws, 4, 1, ["Mã (Ticker)", "Số cổ phiếu (Shares)", "Giá mua (Buy price)", "Giá trị (Value)", "Tỷ trọng (Weight)", "Ngành (Sector)", "Beta", "E(R) CAPM một năm", "E(R) trong kỳ", "VaR 99% một ngày, riêng mã", "Cột dữ liệu"], 44)
    dsm = list(cd)
    for i in range(TOI_DA):
        r = 5 + i
        m = dsm[i] if i < len(dsm) else None
        o(ws, (r, 1), m, nhap=True, dam=True)
        o(ws, (r, 2), cd[m]["sl"] if m else None, SO0, nhap=True)
        o(ws, (r, 3), round(cd[m]["gia_mua"], 2) if m else None, SO0, nhap=True)
        o(ws, (r, 4), f'=IF(A{r}="",0,B{r}*C{r})', SO0)
        o(ws, (r, 5), f"=IF($D$13=0,0,D{r}/$D$13)", PT1)
        o(ws, (r, 6), nganh.get(m, ("", ""))[1] if m else None, nhap=True)
        o(ws, (r, 11), f"=IF(A{r}=\"\",\"\",MATCH(A{r},'3 Lợi suất'!$B$4:${ck}$4,0))", "0", mau="9AA5A2")
        o(ws, (r, 7), f'=IF(A{r}="","",SLOPE(INDEX({vung},0,K{r}),{thi}))', SO2)
        o(ws, (r, 8), f'=IF(A{r}="","",Rf+G{r}*ERP)', PT2)
        o(ws, (r, 9), f'=IF(A{r}="","",H{r}*So_ngay/365)', PT2)
        o(ws, (r, 10), f'=IF(A{r}="",0,-PERCENTILE(INDEX({vung},0,K{r}),p_VaR)*D{r})', SO0)
    o(ws, "A13", "Cả rổ (Portfolio)", dam=True)
    o(ws, "D13", "=SUM(D5:D12)", SO0, dam=True)
    o(ws, "E13", "=SUM(E5:E12)", PT1, dam=True)
    o(ws, "G13", "=" + "+".join(f"E{r}*N(G{r})" for r in range(5, 13)), SO2, dam=True)
    o(ws, "H13", "=Rf+G13*ERP", PT2, dam=True)
    o(ws, "I13", "=H13*So_ngay/365", PT2, dam=True)
    o(ws, "J13", "=SUM(J5:J12)", SO0, dam=True)
    dau_bang(ws, 16, 1, ["Kiểm tra", "Giá trị", "Đạt?", "Ghi chú"], 22)
    kt = [("Số mã", "=COUNTA(A5:A12)", "0", '=IF(B17>=5,"ĐẠT","TRƯỢT")', "Đề: ít nhất 5 mã VN30"), ("Tổng tiền gồm phí", "=D13*(1+Phi)", SO0, '=IF(B18<=Von_co_dinh,"ĐẠT","TRƯỢT")', "Luật nhóm: tối đa 200 triệu"),
          ("Beta tính lại từ lợi suất rổ", f"=SLOPE('5 VaR'!$K$8:$K${n + 6},'5 VaR'!$B$8:$B${n + 6})", SO2, '=IF(ABS(B19-G13)<0.005,"ĐẠT","TRƯỢT")', "Hai cách tính beta phải ra một số"), ("Tỷ trọng cộng lại", "=E13", PT1, '=IF(ABS(B20-1)<0.0001,"ĐẠT","TRƯỢT")', ""),
          ("Mã nặng nhất", "=MAX(E5:E12)", PT1, '=IF(B21<=0.3,"ĐẠT","XEM LẠI")', "Trên 30%: một mã quyết định cả rổ"), ("Đa dạng hóa bớt được bao nhiêu VaR", "=1-'5 VaR'!$O$6/J13", PT1, "", "VaR cả rổ so với cộng VaR từng mã (diversification benefit)")]
    for i, (a, f, d, k, gc) in enumerate(kt):
        r = 17 + i
        o(ws, (r, 1), a)
        o(ws, (r, 2), f, d)
        o(ws, (r, 3), k, canh="center", dam=True)
        o(ws, (r, 4), gc, canh="left")
    dau_bang(ws, 25, 1, ["Ba cách đặt lợi nhuận kỳ vọng thị trường", "Rf", "E(Rm)", "E(R) rổ một năm", "E(R) trong kỳ", "Nhận xét"], 32)
    ba = [("A. Rf đã trừ phần bù vỡ nợ (nhóm chọn)", "=Rf", "=Rf+ERP", "Không tính rủi ro quốc gia hai lần"), ("B. Rf là lợi suất trái phiếu nguyên gốc", "=Loi_suat_TP", "=Loi_suat_TP+ERP", "Cách phổ biến trong bài học, ra số cao hơn"),
          ("C. E(Rm) là mức tăng thật của VN-Index từ đầu 2024", "=Loi_suat_TP", f"=('2 Giá'!$B${cuoi}/'2 Giá'!$B$5)^(365/('2 Giá'!$A${cuoi}-'2 Giá'!$A$5))-1", "Phụ thuộc điểm đầu và cuối, dùng để so sánh thôi")]
    for i, (a, rf, rm, gc) in enumerate(ba):
        r = 26 + i
        o(ws, (r, 1), a)
        o(ws, (r, 2), rf, PT2)
        o(ws, (r, 3), rm, PT2)
        o(ws, (r, 4), f"=B{r}+$G$13*(C{r}-B{r})", PT2, dam=True)
        o(ws, (r, 5), f"=D{r}*So_ngay/365", PT2)
        o(ws, (r, 6), gc, canh="left")
    rong(ws, [46, 17, 15, 18, 13, 34, 9, 13, 12, 18, 9])
    for vc in ("C17:C22",):
        ws.conditional_formatting.add(vc, CellIsRule(operator="equal", formula=['"ĐẠT"'], font=Font(color="1F7A4D", bold=True)))
        ws.conditional_formatting.add(vc, CellIsRule(operator="equal", formula=['"TRƯỢT"'], font=Font(color="B3261E", bold=True)))

    # ------------------------------------------------ 5
    ws = wb.create_sheet("5 VaR")
    tieu_de(ws, "VaR lịch sử 99%, một ngày (1-day 99% historical VaR)", "Giữ tỷ trọng hôm nay, cho rổ sống lại từng ngày từ đầu 2024, rồi hỏi: 1% ngày xấu nhất lỗ từ bao nhiêu?")
    dau_bang(ws, 7, 1, ["Ngày", "VN-Index"] + [None] * TOI_DA + ["Lợi suất rổ", "Lãi lỗ rổ (đồng)"], 30)
    o(ws, "A5", "Tỷ trọng", dam=True)
    for i in range(TOI_DA):
        k = cot(3 + i)
        o(ws, f"{k}5", f"='4 Cố định'!E{5 + i}", PT1)
        ws[f"{k}7"] = f"=IF('4 Cố định'!A{5 + i}=\"\",\"\",'4 Cố định'!A{5 + i})"
    for i in range(1, n):
        r, s = 7 + i, 5 + i
        ws.cell(r, 1, f"='3 Lợi suất'!A{s}").number_format = NGAY
        ws.cell(r, 2, f"='3 Lợi suất'!B{s}").number_format = "0.00%"
        for j in range(TOI_DA):
            ws.cell(r, 3 + j, f"=IF('4 Cố định'!$A${5 + j}=\"\",0,INDEX('3 Lợi suất'!$B{s}:${ck}{s},'4 Cố định'!$K${5 + j}))").number_format = "0.00%"
        ws.cell(r, 11, f"=SUMPRODUCT($C$5:$J$5,C{r}:J{r})").number_format = "0.00%"
        ws.cell(r, 12, f"=K{r}*'4 Cố định'!$D$13").number_format = SO0
    e = 6 + n
    K = f"$K$8:$K${e}"
    dau_bang(ws, 4, 14, ["Kết quả", "Giá trị", "Cách tính"], 22)
    kq = [("Số lợi suất ngày", f"=COUNT({K})", "0", "Từ 3/1/2024 tới phiên gần nhất"), ("VaR 99% một ngày (đồng)", "=O7*'4 Cố định'!D13", SO0, "Số điền vào báo cáo"), ("VaR 99% một ngày (%)", f"=-PERCENTILE({K},p_VaR)", PT2, "PERCENTILE.INC của lợi suất rổ tại 1%"),
          ("Vị trí trong danh sách xếp từ xấu nhất", "=(O5-1)*p_VaR+1", SO2, "VaR nằm giữa hai ngày có thứ hạng này"), ("Lỗ ngày xấu ngay trên VaR", f"=-SMALL({K},ROUNDUP(O8,0))", PT2, ""), ("Lỗ ngày xấu ngay dưới VaR", f"=-SMALL({K},ROUNDDOWN(O8,0))", PT2, ""),
          ("VaR nằm giữa hai số trên?", '=IF(AND(O7>=O9,O7<=O10),"ĐẠT","SAI")', None, "Tự kiểm công thức"), ("Lỗ trung bình khi vượt VaR (đồng)", f"=-AVERAGEIF({K},\"<=\"&-O7)*'4 Cố định'!D13", SO0, "Expected shortfall: ngày tệ thì tệ tới đâu"),
          ("Số ngày lỗ hơn VaR", f"=COUNTIF({K},\"<\"&-O7)", "0", "Kỳ vọng khoảng 1% số ngày"), ("VaR nếu giả định phân phối chuẩn (%)", f"=-(AVERAGE({K})+NORMSINV(p_VaR)*STDEV({K}))", PT2, "Nhỏ hơn VaR lịch sử nghĩa là đuôi dày: có nhiều ngày sập hơn lý thuyết")]
    for i, (a, f, d, gc) in enumerate(kq):
        r = 5 + i
        o(ws, (r, 14), a, dam=i == 1)
        o(ws, (r, 15), f, d, dam=i == 1)
        o(ws, (r, 16), gc, canh="left")
    dau_bang(ws, 17, 14, ["Hạng", "Lợi suất rổ", "Ngày", "VN-Index hôm đó", "Vì sao (điền tay, có nguồn)"], 22)
    for i in range(10):
        r = 18 + i
        o(ws, (r, 14), i + 1, "0")
        o(ws, (r, 15), f"=SMALL({K},N{r})", PT2)
        o(ws, (r, 16), f"=INDEX($A$8:$A${e},MATCH(O{r},{K},0))", NGAY, canh="center")
        o(ws, (r, 17), f"=INDEX($B$8:$B${e},MATCH(O{r},{K},0))", PT2)
        o(ws, (r, 18), None, nhap=True)
    rong(ws, [12, 10] + [8] * 8 + [12, 16, 3, 40, 18, 40, 16, 46])
    ws.freeze_panes = "A8"

    # ------------------------------------------------ 6
    ws = wb.create_sheet("6 Lệnh")
    tieu_de(ws, "Sổ lệnh (Trade log)", "Chép từ data/lenh.csv. Mỗi dòng một lệnh đã khớp.")
    dau_bang(ws, 4, 1, ["Ngày", "Giờ", "Phần", "Nhịp", "Mã", "Chiều", "Số lượng", "Giá khớp", "Phí", "Giá trị (Value)", "Tiền vào ra (Cash flow)", "Người đặt", "Lý do", "Bằng chứng"], 30)
    dl = max(len(lenh), 1)
    for i, x in enumerate(lenh):
        r = 5 + i
        for j, (k, d) in enumerate((("ngay", NGAY), ("gio", None), ("phan", None), ("nhip", "0"), ("ma", None), ("chieu", None), ("so_luong", SO0), ("gia", SO0), ("phi", SO0))):
            o(ws, (r, 1 + j), x[k], d, nhap=True)
        o(ws, (r, 10), f"=G{r}*H{r}", SO0)
        o(ws, (r, 11), f'=IF(F{r}="MUA",-J{r}-I{r},IF(F{r}="CO-TUC",J{r},J{r}-I{r}))', SO0)
        for j, k in ((12, "nguoi"), (13, "ly_do"), (14, "bang_chung")):
            o(ws, (r, j), x[k], canh="left")
    o(ws, "J3", "Tiền mặt còn lại", dam=True)
    o(ws, "K3", f"=Von+SUM(K5:K{4 + dl})", SO0, dam=True)
    rong(ws, [11, 7, 10, 6, 7, 8, 10, 10, 11, 15, 17, 12, 50, 34])
    ws.freeze_panes = "A5"

    # ------------------------------------------------ 7
    ws = wb.create_sheet("7 Vị thế")
    tieu_de(ws, "Vị thế từng mã (Positions)", "Cùng một mã ở phần cố định và phần active được tính riêng, vì đề chỉ cho bán phần mua thêm.")
    dau_bang(ws, 4, 1, ["Phần", "Nhịp", "Mã", "Đã mua (cp)", "Đã bán (cp)", "Còn giữ", "Giá mua bình quân", "Giá nay", "Giá trị", "Điểm cắt", "Lãi lỗ gồm phí (đồng)", "Lãi lỗ %"], 32)
    L = lambda c: f"'6 Lệnh'!${c}$5:${c}${4 + dl}"
    for i, (p, nh, m) in enumerate(sorted(vt)):
        r = 5 + i
        for j, x in enumerate((p, nh, m)):
            o(ws, (r, 1 + j), x, nhap=True)
        dk = f'{L("C")},A{r},{L("D")},B{r},{L("E")},C{r},{L("F")}'
        o(ws, (r, 4), f'=SUMIFS({L("G")},{dk},"MUA")', SO0)
        o(ws, (r, 5), f'=SUMIFS({L("G")},{dk},"BAN")', SO0)
        o(ws, (r, 6), f"=D{r}-E{r}", SO0)
        o(ws, (r, 7), f'=IF(D{r}=0,0,SUMIFS({L("J")},{dk},"MUA")/D{r})', SO0)
        o(ws, (r, 8), ng_.doc_gia(m)[-1]["dong_cua"], SO0, nhap=True)
        o(ws, (r, 9), f"=F{r}*H{r}", SO0)
        o(ws, (r, 10), f'=IF(A{r}="active",G{r}*(1-Cat_lo),"không bán")', SO0)
        o(ws, (r, 11), f'=I{r}+SUMIFS({L("K")},{L("C")},A{r},{L("D")},B{r},{L("E")},C{r})', SO0, dam=True)
        o(ws, (r, 12), f"=IF(D{r}=0,0,K{r}/(D{r}*G{r}))", PT1, dam=True)
    rv = 5 + max(len(vt), 1)
    o(ws, (rv, 1), "Cộng", dam=True)
    o(ws, (rv, 9), f"=SUM(I5:I{rv - 1})", SO0, dam=True)
    o(ws, (rv, 11), f"=SUM(K5:K{rv - 1})", SO0, dam=True)
    o(ws, (rv + 1, 1), "Tiền mặt", dam=True)
    o(ws, (rv + 1, 9), "='6 Lệnh'!K3", SO0, dam=True)
    o(ws, (rv + 2, 1), "Cả quỹ", dam=True)
    o(ws, (rv + 2, 9), f"=I{rv}+I{rv + 1}", SO0, dam=True)
    o(ws, (rv + 2, 11), f"=I{rv + 2}-Von", SO0, dam=True)
    o(ws, (rv + 3, 1), "Khớp?", dam=True)
    o(ws, (rv + 3, 11), f'=IF(ABS(K{rv}-K{rv + 2})<1,"ĐẠT","SAI")', dam=True)
    rong(ws, [11, 7, 8, 12, 12, 11, 14, 11, 16, 12, 18, 11])

    # ------------------------------------------------ 8
    ws = wb.create_sheet("8 Giá trị")
    tieu_de(ws, "Giá trị quỹ mỗi phiên so với VN-Index (Daily value vs benchmark)", "Chép từ data/gia-tri.csv. VN-Index lấy mốc là giá đóng cửa phiên liền trước 28/12.")
    dau_bang(ws, 4, 1, ["Ngày", "Cố định", "Active", "Tiền mặt", "Cả quỹ (Total)", "Lãi lỗ (P&L)", "Quỹ %", "VN-Index", "VN-Index %", "Hơn VN-Index (điểm %)", "Đã dùng ngân sách lỗ", "Lãi lỗ cố định trong ngày", "VaR đầu ngày", "Lỗ hơn VaR?"], 44)
    gt = {x["ngay"]: x for x in doc_gia_tri()}
    vni = {x["ngay"]: x["dong_cua"] for x in ng_.doc_gia("VNINDEX")}
    goc = goc_vnindex(vni) or vni[max(vni)]
    o(ws, "H3", goc, "#,##0.00", nhap=True)
    phien = cac_phien(LUAT["lich"]["bat_dau"], LUAT["lich"]["ket_thuc"])
    for i, d in enumerate(phien):
        r, x = 5 + i, gt.get(str(d))
        o(ws, (r, 1), d, NGAY)
        for c, k in ((2, "co_dinh"), (3, "active"), (4, "tien_mat"), (8, "vnindex")):
            o(ws, (r, c), x[k] if x else None, "#,##0.00" if c == 8 else SO0, nhap=True)
        o(ws, (r, 5), f'=IF(D{r}="",NA(),SUM(B{r}:D{r}))', SO0, dam=True)
        o(ws, (r, 6), f'=IF(D{r}="","",E{r}-Von)', SO0)
        o(ws, (r, 7), f'=IF(D{r}="",NA(),E{r}/Von-1)', PT2)
        o(ws, (r, 9), f'=IF(H{r}="",NA(),H{r}/$H$3-1)', PT2)
        o(ws, (r, 10), f'=IF(D{r}="","",G{r}-I{r})', PT2)
        o(ws, (r, 11), f'=IF(D{r}="","",MAX(0,-F{r})/Lo_toi_da)', PT1)
        o(ws, (r, 12), f'=IF(D{r}="","",B{r}-{"B" + str(r - 1) if i else "\'4 Cố định\'!$D$13"})', SO0)
        o(ws, (r, 13), f"=IF(D{r}=\"\",\"\",'5 VaR'!$O$7*{'B' + str(r - 1) if i else chr(39) + '4 Cố định' + chr(39) + '!$D$13'})", SO0)
        o(ws, (r, 14), f'=IF(D{r}="","",IF(-L{r}>M{r},"CÓ","không"))', canh="center")
    cp = 4 + len(phien)
    for vc in (f"E5:E{cp}", f"G5:G{cp}", f"I5:I{cp}"):
        ws.conditional_formatting.add(vc, FormulaRule(formula=[f"ISNA({vc.split(':')[0]})"], font=Font(color="FFFFFF")))
    bd = LineChart()
    bd.title, bd.height, bd.width = "Quỹ và VN-Index từ 28/12", 9, 22
    bd.add_data(Reference(ws, min_col=7, min_row=4, max_row=cp), titles_from_data=True)
    bd.add_data(Reference(ws, min_col=9, min_row=4, max_row=cp), titles_from_data=True)
    bd.set_categories(Reference(ws, min_col=1, min_row=5, max_row=cp))
    bd.y_axis.number_format, bd.x_axis.number_format = "0.0%", "dd/mm"
    bd.x_axis.delete = bd.y_axis.delete = False
    ws.add_chart(bd, f"A{cp + 3}")
    rong(ws, [12, 15, 15, 15, 16, 14, 10, 11, 11, 13, 13, 16, 14, 11])
    ws.freeze_panes = "B5"

    # ------------------------------------------------ 9
    ws = wb.create_sheet("9 CAPM và thực tế")
    tieu_de(ws, "Kỳ vọng CAPM so với thực tế (CAPM expected vs actual)", "Tách lãi lỗ thật thành: phần nhờ thị trường, phần nhờ chọn mã.")
    dau_bang(ws, 4, 1, ["Mã", "Tỷ trọng", "Beta", "CAPM kỳ vọng trong kỳ", "Giá mua", "Giá cuối kỳ", "Cổ tức mỗi cp", "Thực tế (Actual)", "Thực tế − CAPM", "Phần do thị trường (Beta × thị trường)", "Phần do chọn mã (Alpha)", "Giải thích (điền, có nguồn)"], 44)
    for i in range(TOI_DA):
        r, s = 5 + i, 5 + i
        cdinh = f"'4 Cố định'!A{s}"
        o(ws, (r, 1), f'=IF({cdinh}="","",{cdinh})', dam=True)
        o(ws, (r, 2), f"='4 Cố định'!E{s}", PT1)
        o(ws, (r, 3), f"='4 Cố định'!G{s}", SO2)
        o(ws, (r, 4), f"='4 Cố định'!I{s}", PT2)
        o(ws, (r, 5), f"='4 Cố định'!C{s}", SO0)
        m = dsm[i] if i < len(dsm) else None
        o(ws, (r, 6), ng_.doc_gia(m)[-1]["dong_cua"] if m else None, SO0, nhap=True)
        o(ws, (r, 7), sum(x["gia"] for x in lenh if x["ma"] == m and x["chieu"] == "CO-TUC" and x["phan"] == "co-dinh") if m else None, SO0, nhap=True)
        o(ws, (r, 8), f'=IF(A{r}="","",(F{r}+G{r})/E{r}-1)', PT2, dam=True)
        o(ws, (r, 9), f'=IF(A{r}="","",H{r}-D{r})', PT2)
        o(ws, (r, 10), f'=IF(A{r}="","",Rf*So_ngay/365+C{r}*($H$15-Rf*So_ngay/365))', PT2)
        o(ws, (r, 11), f'=IF(A{r}="","",H{r}-J{r})', PT2, dam=True)
        o(ws, (r, 12), None, nhap=True)
    o(ws, "A13", "Cả rổ", dam=True)
    for k in "DHIJK":
        o(ws, f"{k}13", "=" + "+".join(f"B{r}*N({k}{r})" for r in range(5, 13)), PT2, dam=True)
    o(ws, "C13", "='4 Cố định'!G13", SO2, dam=True)
    o(ws, "A15", "VN-Index trong kỳ (thực tế)", dam=True)
    ve = vni.get(str(LUAT["lich"]["ket_thuc"])) or vni[max(vni)]
    o(ws, "F15", ve, "#,##0.00", nhap=True)
    o(ws, "E15", "='8 Giá trị'!H3", "#,##0.00")
    o(ws, "H15", "=F15/E15-1", PT2, dam=True)
    ghi_chu(ws, "A17", "Cách viết phần này: CAPM nói mức đền bù công bằng cho rủi ro thị trường trong một năm bình thường, không dự báo được một tháng. Vì vậy chênh lệch lớn là bình thường; điểm nằm ở chỗ giải thích được vì sao. Cột J cho biết thị trường kéo rổ đi bao xa, cột K là phần riêng của công ty: tin gì, ngày nào, nguồn nào.", "L20")
    rong(ws, [28, 10, 8, 14, 12, 12, 11, 12, 13, 18, 16, 60])

    # ------------------------------------------------ 10
    ws = wb.create_sheet("10 Kịch bản")
    tieu_de(ws, "Thị trường giảm bao nhiêu thì vỡ trần lỗ? (Stress test)", "Giả định 6 mã active cùng bị cắt ở −9%, phần cố định giảm theo beta. Đây là rủi ro hệ thống, đa dạng hóa không xóa được.")
    dau_bang(ws, 4, 1, ["VN-Index giảm", "Cố định mất (đồng)", "Active mất khi bị cắt hết", "Cả quỹ mất", "So với trần 50 triệu", "Còn trong trần?"], 32)
    for i, d in enumerate((-0.03, -0.05, -0.08, -0.10, -0.15, -0.20)):
        r = 5 + i
        o(ws, (r, 1), d, PT1, nhap=True)
        o(ws, (r, 2), f"=A{r}*'4 Cố định'!$G$13*'4 Cố định'!$D$13", SO0)
        o(ws, (r, 3), "=-Von_active*Lo_cat_thuc", SO0)
        o(ws, (r, 4), f"=B{r}+C{r}", SO0, dam=True)
        o(ws, (r, 5), f"=-D{r}/Lo_toi_da", PT1)
        o(ws, (r, 6), f'=IF(-D{r}<=Lo_toi_da,"CÒN","VỠ")', canh="center", dam=True)
    o(ws, "A13", "VN-Index giảm tới đâu thì chạm trần 50 triệu", dam=True)
    o(ws, "D13", "=-(Lo_toi_da-Von_active*Lo_cat_thuc)/('4 Cố định'!G13*'4 Cố định'!D13)", PT1, dam=True)
    dau_bang(ws, 16, 1, ["Ngân sách lỗ", "Đồng", "Cách tính"], 22)
    ns = [("Trần lỗ", "=Lo_toi_da", "10% vốn"), ("6 mã active cùng bị cắt", "=Von_active*Lo_cat_thuc", "300 triệu × 9%"), ("Còn lại cho phần cố định", "=B17-B18", ""), ("Tương đương cố định giảm", "=B19/'4 Cố định'!D13", "Phần này không cắt được nên phải chọn mã ít biến động"), ("Sau mốc dừng −30 triệu, cố định được giảm thêm", "=(Lo_toi_da-Cau_dao)/'4 Cố định'!D13", "Vì active đã bán hết")]
    for i, (a, f, gc) in enumerate(ns):
        o(ws, (17 + i, 1), a)
        o(ws, (17 + i, 2), f, PT1 if i >= 3 else SO0, dam=True)
        o(ws, (17 + i, 3), gc, canh="left")
    ws.conditional_formatting.add("F5:F10", CellIsRule(operator="equal", formula=['"VỠ"'], font=Font(color="B3261E", bold=True)))
    rong(ws, [46, 20, 40, 18, 18, 14])

    # ------------------------------------------------ 11, 12, 13, 14
    ws = wb.create_sheet("11 Khẩu vị")
    tieu_de(ws, "Khẩu vị rủi ro theo tuần (Risk appetite over time)", "1 = chỉ muốn giữ vốn, 5 = chấp nhận mất 10% để có cơ hội lãi lớn. Chấm riêng, không bàn trước.")
    kv = _csv("khau-vi.csv")
    dau_bang(ws, 4, 1, ["Ngày", "Tên", "Điểm 1–5", "Vì sao", "Sự kiện tuần này làm mình đổi ý"], 22)
    for i, x in enumerate(kv):
        for j, k in enumerate(("ngay", "ten", "diem", "vi_sao", "su_kien")):
            v = x.get(k, "")
            o(ws, (5 + i, 1 + j), float(v) if k == "diem" and v else v, "0" if k == "diem" else None, nhap=True, canh="left")
    dau_bang(ws, 4, 7, ["Tuần", "Trung bình", "Cao nhất − thấp nhất"], 22)
    for i, t in enumerate(sorted({x["ngay"] for x in kv if x.get("ngay")})):
        r = 5 + i
        o(ws, (r, 7), t)
        o(ws, (r, 8), f'=IFERROR(AVERAGEIF($A$5:$A${5 + len(kv)},G{r},$C$5:$C${5 + len(kv)}),"")', SO2)
        o(ws, (r, 9), f'=IF(COUNTIF($A$5:$A${5 + len(kv)},G{r})=0,"",SUMPRODUCT(MAX(($A$5:$A${5 + len(kv)}=G{r})*$C$5:$C${5 + len(kv)}))-(6-SUMPRODUCT(MAX(($A$5:$A${5 + len(kv)}=G{r})*(6-$C$5:$C${5 + len(kv)})))))', "0")
    rong(ws, [12, 10, 10, 50, 50, 3, 12, 12, 18])
    for ten, tep_, tieu, cots, r_ in (("12 Quyết định", "quyet-dinh.csv", "Nhật ký quyết định (Decision log)", ["Ngày", "Quyết định", "Vì sao", "Ý kiến ngược lại", "Ai chốt", "Kết quả sau này"], [12, 50, 60, 50, 10, 40]),
                                     ("13 Đóng góp", "dong-gop.csv", "Ai làm gì, đúng hạn không (Contribution log)", ["Tuần", "Tên", "Việc đã làm", "Đúng hạn", "Bằng chứng (link commit, file)"], [12, 10, 70, 12, 60])):
        ws = wb.create_sheet(ten)
        tieu_de(ws, tieu, f"Chép từ data/{tep_}")
        dau_bang(ws, 4, 1, cots, 22)
        for i, x in enumerate(_csv(tep_)):
            for j, v in enumerate(x.values()):
                o(ws, (5 + i, 1 + j), v, canh="left")
        rong(ws, r_)
    ws = wb.create_sheet("14 Nguồn")
    tieu_de(ws, "Nguồn dữ liệu (Data sources)")
    dau_bang(ws, 4, 1, ["Dữ liệu", "Nguồn", "Ngày lấy", "Ghi chú"], 22)
    for i, d in enumerate([("Giá đóng cửa, giá điều chỉnh, VN-Index", "VNDirect, api-finfo.vndirect.com.vn", ngay[-1], "Giá điều chỉnh cổ tức và chia tách"), ("Danh sách VN30, giá trong phiên", "SSI iBoard, iboard.ssi.com.vn", str(hom_nay()), ""),
                           ("Lợi suất trái phiếu chính phủ 10 năm", C["nguon_loi_suat"], str(C["ngay_loi_suat"]), "VBMA cùng ngày ghi 4,39%; chênh 0,12 điểm % chỉ đổi kỳ vọng một tháng 0,01 điểm %"), ("Phần bù rủi ro và phần bù vỡ nợ Việt Nam", C["nguon_phan_bu"], "2026-01-05", "Damodaran, NYU Stern"),
                           ("Lỗ thực tế khi cắt ở −7%", "Nhóm tự đo trên giá HOSE từ 2018", "2026-12-24", "docs/10-bang-chung.md")]):
        for j, x in enumerate(d):
            o(ws, (5 + i, 1 + j), x, canh="left")
    rong(ws, [44, 70, 14, 70])
    for w in wb.worksheets:
        w.page_setup.orientation, w.page_setup.fitToWidth, w.page_setup.fitToHeight = "landscape", 1, 0
        w.sheet_properties.pageSetUpPr.fitToPage = True
    tep.parent.mkdir(exist_ok=True)
    wb.save(tep)
    return tep, vi_du
