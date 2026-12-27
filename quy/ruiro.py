"""Dựng model/rui-ro.xlsx: hôm nay phải bán mã nào, nếu sai thì mất bao nhiêu, một ngày rất xấu mất bao nhiêu.

Lệnh lấy từ data/lenh.csv, giá lấy trên mạng, luật lấy từ luat.toml. Không phải gõ gì. Kết quả trong file là công thức sống.
"""
import datetime as dt

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as cot

from . import nguon as ng_
from .danhmuc import gia_cu, tien_mat, vi_the
from .kieu import NEN, NGAY, PT1, PT2, SO0, SO2, VIEN, dau_bang, ghi_chu, o, rong, tieu_de
from .luat import GOC, LUAT, cong_phien, ng

TEP = GOC / "model" / "rui-ro.xlsx"
V, R, P = LUAT["von"], LUAT["rui_ro"], LUAT["phi"]
T1, T3, T4, T5 = "'1 Phải bán mã nào'!", "'3 Ngày xấu (VaR)'!", "'4 Giá'!", "'5 Luật'!"
VON, MOC, TRAN, CAT, LO_THAT, GAN, XS = (f"{T5}$B${i}" for i in range(5, 12))
DO, CAM, XANH, XAM = (PatternFill("solid", bgColor=x) for x in ("F9D7D3", "FCE8C8", "DDF0E3", "E5E7EB"))
CHU_DO = Font(color="B3261E", bold=True)


def _bang_ket(ws, hang, cot_cuoi, tieu, dong):
    """Bảng ba cột: mục, giá trị, nghĩa là gì. dong = [(mục, giá trị, dạng số, đậm)] kèm lời giải thích ở cuối."""
    dau_bang(ws, hang, 1, [tieu, "Giá trị", "Nghĩa là gì"], 24)
    for c in range(4, cot_cuoi + 1):
        ws.cell(hang, c).fill = PatternFill("solid", fgColor=NEN)
    for i, (muc, gt, dang, dam, nhap, nghia) in enumerate(dong, hang + 1):
        o(ws, (i, 1), muc, dam=dam)
        o(ws, (i, 2), gt, dang, nhap=nhap, dam=dam).alignment = Alignment(horizontal="right")
        o(ws, (i, 3), nghia)
        for c in range(4, cot_cuoi + 1):
            ws.cell(i, c).border = VIEN


def tao(lenh, kq, luc, tep=None, vi_du=False):
    """kq = {mã: {gia, ngay, luc, nguon}}. Trả về đường dẫn file, hoặc None nếu chưa mua danh mục cố định."""
    vt = {k: v for k, v in vi_the(lenh).items() if v["sl"] > 0}
    ac = sorted((k, v) for k, v in vt.items() if k[0] == "active")
    cd = sorted((k, v) for k, v in vt.items() if k[0] == "co-dinh")
    if not cd:
        return None
    cu = set(gia_cu(kq, luc))
    wb = Workbook()
    a = wb.active
    a.title = "1 Phải bán mã nào"
    b, c, d, e = (wb.create_sheet(x) for x in ("2 Sai thì mất bao nhiêu", "3 Ngày xấu (VaR)", "4 Giá", "5 Luật"))

    # ------------------------------------------------ 5 Luật
    tieu_de(e, "Luật của nhóm", "Đọc từ luat.toml. Chỉ Quân đổi, và đổi ở luat.toml.")
    dau_bang(e, 4, 1, ["Mục", "Giá trị", "Ghi chú"], 24)
    for i, (m, x, f, g) in enumerate([("Vốn ban đầu (đồng)", V["tong"], SO0, "Đề bài"), ("Mốc dừng: cả quỹ lỗ tới đây (đồng)", R["cau_dao"], SO0, "Bán hết active, ngừng mua"), ("Lỗ tối đa (đồng)", R["lo_toi_da"], SO0, "10% vốn"),
                                      ("Cắt lỗ mỗi mã active", R["cat_lo"], PT1, "So với giá mua"), ("Lỗ thật khi cắt", 0.09, PT1, "Lúc bán được giá thường đã trượt thêm"), ("Gần điểm cắt", R["gan_cat"], PT1, "Còn cách chừng này thì báo trước cho Quân"),
                                      ("Xác suất VaR", R["var_xac_suat"], PT1, "Đề: 99%, một ngày"), ("Ngày xem", luc.date(), NGAY, f"Lúc {luc:%H:%M}")], 5):
        o(e, (i, 1), m)
        o(e, (i, 2), x, f, nhap=True)
        o(e, (i, 3), g)
    HOM_NAY = f"{T5}$B$12"
    rong(e, [38, 16, 46])

    # ------------------------------------------------ 1 Phải bán mã nào
    h0 = 18
    h1 = h0 + max(len(ac), 1) - 1
    q0, q1 = h1 + 1, h1 + len(cd)
    cong = q1 + 1
    act = lambda k: f"${k}${h0}:${k}${h1}"
    het = lambda k: f"${k}${h0}:${k}${q1}"
    gom = lambda *nhan: "&".join(f'IF(OR({",".join(f"I{r}=" + chr(34) + n + chr(34) for n in nhan)}),A{r}&"  ","")' for r in range(h0, h1 + 1))
    khong = lambda chu: f'=IF(TRIM({chu})="","Không có",TRIM({chu}))'
    co_cu = f'COUNTIF({het("N")},"*CŨ")'
    tieu_de(a, "Model rủi ro: hôm nay phải bán mã nào?" + (" — SỐ CHẠY THỬ" if vi_du else ""), f"Máy tự lấy lệnh, giá và luật lúc {luc:%H:%M} ngày {luc:%d/%m/%Y}. Không phải gõ gì. Muốn thử thì đổi số ở ô vàng.")
    _bang_ket(a, 4, 9, "Kết luận", [
        ("Quỹ có phải dừng không?", f'=IF({co_cu}>0,"CHƯA BIẾT",IF(B9<=-{MOC},"DỪNG","CHƯA"))', None, True, False, "DỪNG: cả quỹ đã lỗ 30 triệu, bán hết active, ngừng mua"),
        ("Mã phải bán hôm nay", khong(gom("CẮT", "HẾT HẠN")), None, True, False, "Nhắn Quân bán hết trước 14:45"),
        ("Mã phải đọc lại giá", f'=IF({co_cu}=0,"Không có",{co_cu}&" mã")', None, True, False, "Giá đang cũ: mở bảng điện, đọc giá, chạy lại"),
        ("Cả quỹ đang có (đồng)", f'=SUM({het("H")})+B13', SO0, True, False, "Cố định, active và tiền mặt"),
        ("Lãi lỗ cả quỹ (đồng)", f"=B8-{VON}", SO0, True, False, "So với 500 triệu ban đầu"),
        ("Còn cách mốc dừng (đồng)", f"={MOC}+MIN(0,B9)", SO0, True, False, "Lỗ thêm chừng này là phải bán hết active"),
        ("Đã dùng bao nhiêu mức lỗ tối đa", f"=MAX(0,-B9)/{TRAN}", PT1, False, False, "100% là lỗ 50 triệu"),
        ("Nếu mọi mã active cùng bị cắt (đồng)", f'=B9+SUM({act("K")})', SO0, False, False, "Tính mỗi mã lỗ 9%, vì lúc bán giá thường trượt thêm"),
        ("Tiền mặt (đồng)", tien_mat(lenh), SO0, False, True, "Từ sổ lệnh: đã trừ tiền mua và phí, cộng tiền bán và cổ tức")])
    dau_bang(a, h0 - 1, 1, ["Mã", "Phần", "Số cổ phiếu", "Giá mua", "Giá nay", "Lãi lỗ", "Điểm cắt", "Giá trị (đồng)", "Model báo", "Còn cách điểm cắt", "Nếu cắt thì mất thêm (đồng)", "Bán được từ", "Bán muộn nhất", "Giá lấy lúc"])
    for r, (k, v) in enumerate(ac or [(("active", 0, None), None)], h0):
        m = k[2]
        g = kq.get(m, {})
        o(a, f"A{r}", m or "chưa mua mã active nào", nhap=True, dam=True)
        o(a, f"B{r}", f"nhịp {k[1]}" if m else None, nhap=True, canh="center")
        for x, y in (("C", v and v["sl"]), ("D", v and v["gia_mua"]), ("E", g.get("gia"))):
            o(a, f"{x}{r}", y, SO0, nhap=True)
        o(a, f"F{r}", f'=IF(N(C{r})=0,"",E{r}/D{r}-1)', PT1)
        o(a, f"G{r}", f'=IF(N(C{r})=0,"",D{r}*(1-{CAT}))', SO0)
        o(a, f"H{r}", f"=N(C{r})*N(E{r})", SO0)
        o(a, f"I{r}", f'=IF(N(C{r})=0,"",IF({HOM_NAY}>=M{r},"HẾT HẠN",IF(RIGHT(N{r},2)="CŨ","GIÁ CŨ",IF(E{r}<=G{r},IF({HOM_NAY}<L{r},"CẮT, CHỜ NGÀY BÁN","CẮT"),IF(E{r}/G{r}-1<={GAN},"GẦN CẮT","ổn")))))', dam=True, canh="center")
        o(a, f"J{r}", f'=IF(N(C{r})=0,"",E{r}/G{r}-1)', PT1)
        o(a, f"K{r}", f"=IF(N(C{r})=0,0,MIN(0,C{r}*D{r}*(1-{LO_THAT})-H{r}))", SO0)
        o(a, f"L{r}", cong_phien(v["ngay"], P["cho_ban_phien"]) if m else None, NGAY, canh="center")
        o(a, f"M{r}", LUAT["nhip"][str(k[1])]["ban_muon_nhat"] if m else None, NGAY, canh="center")
        o(a, f"N{r}", _luc(g, m in cu) if m else None, canh="center")
    for r, (k, v) in enumerate(cd, q0):
        g = kq[k[2]]
        o(a, f"A{r}", k[2], nhap=True, dam=True)
        o(a, f"B{r}", "cố định", nhap=True, canh="center")
        for x, y in (("C", v["sl"]), ("D", v["gia_mua"]), ("E", g["gia"])):
            o(a, f"{x}{r}", y, SO0, nhap=True)
        o(a, f"F{r}", f"=E{r}/D{r}-1", PT1)
        o(a, f"H{r}", f"=C{r}*E{r}", SO0)
        o(a, f"G{r}", "không cắt").alignment = Alignment(horizontal="right")
        o(a, f"I{r}", "không được bán", canh="center")
        for x in "JKLM":
            o(a, f"{x}{r}", None)
        o(a, f"N{r}", _luc(g, k[2] in cu), canh="center")
    o(a, f"A{cong}", "Cộng cổ phiếu", dam=True)
    o(a, f"H{cong}", f'=SUM({het("H")})', SO0, dam=True)
    o(a, f"K{cong}", f'=SUM({act("K")})', SO0, dam=True)
    ghi_chu(a, f"A{cong + 2}", "Số để thử cách model báo, không phải mã nhóm chọn. File thật là model/rui-ro.xlsx, máy tự dựng từ sổ lệnh." if vi_du else "Đừng gõ tay rồi lưu vào file này, lần dựng sau sẽ mất. Lệnh ghi sai thì sửa ở data/lenh.csv.", f"N{cong + 2}")
    vung = f"I{h0}:I{h1}"
    for nhan, nen, chu in (("CẮT", DO, CHU_DO), ("HẾT HẠN", DO, CHU_DO), ("CẮT, CHỜ NGÀY BÁN", CAM, None), ("GẦN CẮT", CAM, None), ("GIÁ CŨ", XAM, None), ("ổn", XANH, None)):
        a.conditional_formatting.add(vung, CellIsRule(operator="equal", formula=[f'"{nhan}"'], fill=nen, font=chu))
    a.conditional_formatting.add("B5", FormulaRule(formula=['$B$5<>"CHƯA"'], fill=DO, font=CHU_DO))
    a.conditional_formatting.add("B6:B7", FormulaRule(formula=['B6<>"Không có"'], fill=DO, font=CHU_DO))
    rong(a, [36, 22, 13, 11, 11, 10, 11, 15, 21, 12, 16, 12, 12, 17])
    a.freeze_panes = "B5"

    # ------------------------------------------------ 4 Giá
    mas, k = [x[0][2] for x in cd], len(cd)
    ngay, g = ng_.khop_ngay(mas, LUAT["loc"]["gia_tu"])
    cuoi, ro = 4 + len(ngay), cot(4 + 2 * k)
    tieu_de(d, "Giá đóng cửa điều chỉnh và lợi suất ngày", f"VNDirect, tới {ng(ngay[-1])}. Phiên một mã không có giá thì giữ giá phiên trước.")
    o(d, "B3", "Giá", dam=True)
    o(d, (3, 3 + k), "Lợi suất ngày", dam=True)
    dau_bang(d, 4, 1, ["Ngày"] + ["VN-Index", *mas] * 2 + ["Cả rổ"])
    for i, n in enumerate(ngay, 5):
        d.cell(i, 1, dt.date.fromisoformat(n)).number_format = NGAY
        for j, m in enumerate(["VNINDEX", *mas]):
            d.cell(i, 2 + j, g[m][i - 5]).number_format = "#,##0" if j else "#,##0.00"
            if i > 5:
                d.cell(i, 3 + k + j, f"={cot(2 + j)}{i}/{cot(2 + j)}{i - 1}-1").number_format = PT2
        if i > 5:
            d.cell(i, 4 + 2 * k, "=" + "+".join(f"{cot(4 + k + j)}{i}*{T3}$C${5 + j}" for j in range(k))).number_format = PT2
    rong(d, [12] + [11] * (3 + 2 * k))
    d.freeze_panes = "B5"
    RO, VN, NG = (f"{T4}${x}$6:${x}${cuoi}" for x in (ro, cot(3 + k), "A"))

    # ------------------------------------------------ 3 Ngày xấu
    tc = 5 + k  # dòng cả rổ
    kq0 = tc + 3
    tieu_de(c, "Một ngày rất xấu thì phần cố định mất bao nhiêu? (VaR 99%, một ngày)", "Lấy tỷ trọng hôm nay, cho rổ sống lại mọi phiên từ đầu 2024, rồi xem những phiên tệ nhất. Số nộp thầy là số tính ngày 28/12.")
    dau_bang(c, 4, 1, ["Mã cố định", "Giá trị (đồng)", "Tỷ trọng", "Beta"], 24)
    for i in range(k):
        r = 5 + i
        o(c, f"A{r}", f"={T1}A{q0 + i}", dam=True)
        o(c, f"B{r}", f"={T1}H{q0 + i}", SO0)
        o(c, f"C{r}", f"=B{r}/$B${tc}", PT1)
        x = cot(4 + k + i)
        o(c, f"D{r}", f"=SLOPE({T4}${x}$6:${x}${cuoi},{VN})", SO2)
    o(c, f"A{tc}", "Cả rổ", dam=True)
    o(c, f"B{tc}", f"=SUM(B5:B{tc - 1})", SO0, dam=True)
    o(c, f"C{tc}", f"=SUM(C5:C{tc - 1})", PT1, dam=True)
    o(c, f"D{tc}", f"=SLOPE({RO},{VN})", SO2, dam=True)
    pv = f"B{kq0 + 2}"
    _bang_ket(c, kq0, 5, "Kết quả", [
        ("VaR 99% một ngày (đồng)", f"={pv}*B{tc}", SO0, True, False, "100 phiên thì khoảng 99 phiên lỗ ít hơn mức này"),
        ("VaR 99% một ngày (%)", f"=-PERCENTILE({RO},{XS})", PT2, False, False, "Lấy từ những phiên xấu nhất của rổ"),
        ("Vượt qua mức đó thì lỗ trung bình (đồng)", f'=-AVERAGEIF({RO},"<="&-{pv})*B{tc}', SO0, False, False, "Expected shortfall"),
        ("Số phiên lỗ hơn VaR", f'=COUNTIF({RO},"<"&-{pv})', SO0, False, False, f"Trong {len(ngay) - 1} phiên"),
        ("Đủ số liệu không?", f'=IF(COUNT({RO})={len(ngay) - 1},"ĐỦ","THIẾU")', None, False, False, "Mỗi phiên phải có đủ giá mọi mã")])
    m0 = kq0 + 8
    dau_bang(c, m0, 1, ["10 phiên tệ nhất", "Cả rổ", "Ngày", "VN-Index hôm đó"], 24)
    for i in range(1, 11):
        r = m0 + i
        o(c, f"A{r}", i).alignment = Alignment(horizontal="left")
        o(c, f"B{r}", f"=SMALL({RO},A{r})", PT2)
        o(c, f"C{r}", f"=INDEX({NG},MATCH(B{r},{RO},0))", NGAY, canh="center")
        o(c, f"D{r}", f"=INDEX({VN},MATCH(B{r},{RO},0))", PT2)
    rong(c, [40, 16, 14, 16, 30])

    # ------------------------------------------------ 2 Sai thì mất bao nhiêu
    tieu_de(b, "Nếu sai thì cả quỹ mất bao nhiêu?", "Giả định xấu: mọi mã active cùng bị cắt, phần cố định giảm theo VN-Index từ giá hôm nay.")
    dau_bang(b, 4, 1, ["VN-Index giảm thêm", "Cố định mất thêm (đồng)", "Active mất thêm khi cắt hết (đồng)", "Lãi lỗ cả quỹ (đồng)", "Tới mốc dừng 30 triệu?", "Quá 50 triệu?"], 34)
    for r, x in enumerate((0, -.03, -.05, -.08, -.10, -.15), 5):
        o(b, f"A{r}", x, PT1, nhap=True)
        o(b, f"B{r}", f"=A{r}*{T3}$D${tc}*{T3}$B${tc}", SO0)
        o(b, f"C{r}", f"={T1}$K${cong}", SO0)
        o(b, f"D{r}", f"={T1}$B$9+B{r}+C{r}", SO0, dam=True)
        o(b, f"E{r}", f'=IF(D{r}<=-{MOC},"TỚI","chưa")', canh="center")
        o(b, f"F{r}", f'=IF(D{r}<-{TRAN},"QUÁ","chưa")', canh="center")
    b.conditional_formatting.add("E5:F10", FormulaRule(formula=['OR(E5="TỚI",E5="QUÁ")'], fill=DO, font=CHU_DO))
    _bang_ket(b, 13, 4, "Trước khi mua thêm một mã", [
        ("Số tiền định mua (đồng)", V["moi_ma_active"], SO0, False, True, "Mỗi mã active 50 triệu"),
        ("Mã đó bị cắt thì mất (đồng)", f"=B14*{LO_THAT}", SO0, False, False, "Tính 9%, không phải 7%"),
        ("Quỹ còn cách mốc dừng (đồng)", f"={T1}B10", SO0, False, False, "Lấy từ trang 1"),
        ("Sau khi mã đó bị cắt thì còn (đồng)", "=B16-B15", SO0, False, False, "Số âm: chỉ cần mã này sai là quỹ tới mốc dừng"),
        ("Nói gì với Quân?", '=IF(B16<=0,"ĐÃ TỚI MỐC, NGỪNG MUA",IF(B17<=0,"SAI MỘT MÃ LÀ DỪNG","CÒN CHỖ CHO SAI"))', None, True, False, "Quân quyết ở cuộc họp")])
    rong(b, [38, 28, 24, 22, 18, 16])

    for w in wb.worksheets:
        w.page_setup.orientation, w.page_setup.fitToWidth, w.page_setup.fitToHeight = "landscape", 1, 0
        w.sheet_properties.pageSetUpPr.fitToPage = True
    tep = tep or TEP
    tep.parent.mkdir(exist_ok=True)
    wb.save(tep)
    return tep


def _luc(g, cu):
    return f"{g['luc'] + ' ' if g['luc'] else ''}{ng(g['ngay'])}{' CŨ' if cu else ''}"
