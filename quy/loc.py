"""Ba bộ lọc cổ phiếu. Máy chỉ thu hẹp danh sách; người viết hồ sơ mới là người chọn.

  co-dinh     rổ VN30 mua 28/12 và không được bán
  tet         nhịp 1, mã hưởng lợi Tết đang khỏe hơn VN-Index
  nguoc-dong  nhịp 2 và 3, mã lớn bị bán quá tay
"""
import csv
import datetime as dt
import statistics as st

from . import nguon as ng_
from .luat import DATA, GOC, LUAT, bang, hom_nay, pt, so
from .tinh import beta, loi_suat, tuong_quan

L = LUAT["loc"]
CK = "8700"  # ngành chứng khoán: so P/B thay cho P/E
CHU_KY = ("0500", "1300", "1700")  # dầu khí, hóa chất, thép: P/E thấp nhất thường lúc lãi đang ở đỉnh


def _de_y(ma, ma_nganh, g9):
    """Bẫy P/E thấp: lãi đang ở đỉnh chu kỳ hoặc tăng đột biến. Đối chiếu thêm P/B."""
    ly = (["hàng chu kỳ"] if ma_nganh in CHU_KY else []) + (["lãi tăng đột biến"] if (g9 or 0) >= 1 else [])
    if not ly or ma_nganh == CK:
        return "", True
    pb = [v for _, v in ng_.dinh_gia_lich_su(ma, "PRICE_TO_BOOK")]
    if len(pb) < 200:
        return ", ".join(ly), True
    re = pb[-1] < st.median(pb)
    return f"⚠️ {', '.join(ly)}: P/B {so(pb[-1], 1)} so với {so(st.median(pb), 1)}", re


def _luu(ten, chu):
    t = GOC / "ket-qua" / f"{hom_nay()}-loc-{ten}.md"
    t.parent.mkdir(exist_ok=True)
    t.write_text(chu + "\n", encoding="utf-8")
    return t.relative_to(GOC).as_posix()


def _doi(gia, n):
    return gia[-1] / gia[-1 - n] - 1 if len(gia) > n and gia[-1 - n] else None


# ---------------------------------------------------------------- rổ cố định
def loc_co_dinh():
    nganh, v30 = ng_.nganh(), ng_.vn30()
    bo_nganh = [m for m in v30 if nganh.get(m, ("",))[0] in L["nganh_cam"]]
    con = [m for m in v30 if m not in bo_nganh]
    gia = ng_.nhieu(ng_.gia_lich_su, con)
    moi = [m for m in con if gia[m][0]["ngay"] > str(L["gia_tu"] + dt.timedelta(days=10))]
    con = [m for m in con if m not in moi]
    vni = ng_.gia_lich_su("VNINDEX")
    pe = ng_.nhieu(lambda m: ng_.dinh_gia_lich_su(m, "PRICE_TO_BOOK" if nganh[m][0] == CK else "PRICE_TO_EARNINGS"), con)
    cs, lai = ng_.nhieu(ng_.chi_so, con), ng_.lai_cac_quy(con)
    rm = {x["ngay"]: x["dieu_chinh"] for x in vni}
    d = {}
    for m in con:
        g = gia[m]
        ngay = [x["ngay"] for x in g if x["ngay"] in rm]
        gm = [x["dieu_chinh"] for x in g if x["ngay"] in rm]
        r, k = loi_suat(gm), loi_suat([rm[n] for n in ngay])
        dg = [v for _, v in pe[m]]
        thang = [gm[i] / gm[i - 21] - 1 for i in range(21, len(gm))]
        d[m] = dict(nganh=nganh[m], ck=nganh[m][0] == CK, dg=dg[-1], dg_giua=st.median(dg), g9=ng_.tang_truong_9t(lai.get(m, {})),
                    tien_rong=(cs[m].get("NET_CASH_TO_EQUITY_AQ") or (None,))[0], bd=st.pstdev(r[-60:]),
                    gtgd=st.fmean(x["gtgd"] for x in g[-20:]) / 1e9, beta=beta(r, k), thang_xau=min(thang), gia=g[-1]["dong_cua"])
    y = ng_.nhieu(lambda m: _de_y(m, d[m]["nganh"][0], d[m]["g9"]), con)
    giua = st.median(x["bd"] for x in d.values())
    for m, x in d.items():
        x["y"], re_ca_pb = y[m]
        x["dat"] = [x["dg"] < x["dg_giua"] and re_ca_pb, x["g9"] is not None and x["g9"] >= 0,
                    x["ck"] or x["tien_rong"] is None or x["tien_rong"] > -L["no_rong_toi_da"], x["bd"] <= giua]
    xep = sorted(d, key=lambda m: (-sum(d[m]["dat"]), m))
    dau = lambda ok: "✅" if ok else "❌"
    dong = []
    for m in xep:
        x = d[m]
        dong.append([f"**{m}**", x["nganh"][1], f"{sum(x['dat'])}/4",
                     f"{dau(x['dat'][0])} {'P/B' if x['ck'] else 'P/E'} {so(x['dg'], 1)} so với {so(x['dg_giua'], 1)}",
                     f"{dau(x['dat'][1])} {pt(x['g9'], 0)}",
                     "không áp dụng" if x["ck"] else f"{dau(x['dat'][2])} " + ("tiền mặt nhiều hơn nợ" if (x["tien_rong"] or 0) >= 0 else f"nợ ròng {so(-x['tien_rong'], 1)} lần vốn"),
                     f"{dau(x['dat'][3])} {pt(x['bd'], 2, False)}", so(x["beta"], 2), pt(x["thang_xau"], 0), so(x["gia"]), so(x["gtgd"]), x["y"]])
    ngay = vni[-1]["ngay"]
    chu = f"""# Lọc rổ cố định, giá đóng cửa {dt.date.fromisoformat(ngay):%d/%m/%Y}

VN30 có {len(v30)} mã. Bỏ {len(bo_nganh)} mã ngân hàng và bất động sản ({', '.join(bo_nganh)}). Bỏ {len(moi)} mã chưa có giá từ đầu 2024 nên không tính được VaR theo đề ({', '.join(moi) or 'không có'}). Còn {len(con)} mã.

{bang(['Mã', 'Ngành', 'Đạt', 'Rẻ hơn chính nó 3 năm qua', 'Lãi 9 tháng 2026', 'Nợ', f'Biến động 60 phiên (giữa rổ {pt(giua, 2, False)})', 'Beta', 'Tháng tệ nhất từ 2024', 'Giá', 'Tỷ đồng/phiên', 'Cần để ý'], dong)}

Cách đọc: 4/4 xem trước, 3/4 được chọn nếu nêu rõ tiêu chí trượt và vì sao vẫn chấp nhận, từ 2/4 trở xuống thì loại. Biến động là độ lệch chuẩn của lợi suất ngày. Đây là danh sách để viết hồ sơ, chưa phải lựa chọn của nhóm."""
    return chu + f"\n\nĐã lưu: {_luu('co-dinh', chu)}", d


# ---------------------------------------------------------------- phần chung cho hai bộ lọc active
def _nen_active():
    nganh, san = ng_.nganh(), ng_.ca_san()
    vni = [x["dieu_chinh"] for x in ng_.gia_lich_su("VNINDEX")]
    moi_nhat = max(v[-1]["ngay"] for v in san.values())
    d = {}
    for m, g in san.items():
        if len(g) < 61 or g[-1]["ngay"] != moi_nhat:
            continue
        gc = [x["dieu_chinh"] for x in g]
        d[m] = dict(nganh=nganh.get(m, ("", "chưa rõ")), gia=g[-1]["dong_cua"], gtgd=st.fmean(x["gtgd"] for x in g[-20:]) / 1e9,
                    p20=_doi(gc, 20), p60=_doi(gc, 60), p5=_doi(gc, 5), tu_day=gc[-1] / min(gc[-60:]) - 1,
                    ma20=gc[-1] / st.fmean(gc[-20:]) - 1, ngay=[x["ngay"] for x in g], gc=gc, bd=st.pstdev(loi_suat(gc[-61:])))
    hang = sorted(d, key=lambda m: -d[m]["gtgd"])
    for i, m in enumerate(hang, 1):
        d[m]["hang"] = i
    return d, dict(p20=_doi(vni, 20), p60=_doi(vni, 60), duoi_dinh=vni[-1] / max(vni[-250:]) - 1, diem=vni[-1]), moi_nhat


# ---------------------------------------------------------------- nhịp 2 và 3
def cham(ds, d):
    """Điền định giá, lãi, nợ, khối ngoại và 4 tiêu chí của máy vào d[mã], cho từng mã trong ds."""
    nganh = {m: d[m]["nganh"][0] for m in ds}
    pe = ng_.nhieu(lambda m: ng_.dinh_gia_lich_su(m, "PRICE_TO_BOOK" if nganh[m] == CK else "PRICE_TO_EARNINGS"), ds)
    cs, lai, nn = ng_.nhieu(ng_.chi_so, ds), ng_.lai_cac_quy(ds) if ds else {}, ng_.nhieu(ng_.khoi_ngoai, ds)
    y = ng_.nhieu(lambda m: _de_y(m, nganh[m], ng_.tang_truong_9t(lai.get(m, {}))), ds)
    for m in ds:
        x, v = d[m], [g for _, g in (pe.get(m) or [])]
        x["dg"], x["dg_giua"] = (v[-1], st.median(v)) if len(v) > 200 else (None, None)
        x["lai"] = q = lai.get(m, {})
        x["g9"], x["q4"] = ng_.tang_truong_9t(q), q.get("2025-12-31", (None, None))[1]
        x["tien_rong"] = ((cs.get(m) or {}).get("NET_CASH_TO_EQUITY_AQ") or (None,))[0]
        x["nn20"] = sum(v for _, v in (nn.get(m) or [])[-20:]) / 1e9
        x["y"], re_ca_pb = y.get(m) or ("", True)
        x["dat"] = [x["dg"] is not None and x["dg"] < x["dg_giua"] and re_ca_pb, x["g9"] is not None and x["g9"] >= 0,
                    nganh[m] == CK or x["tien_rong"] is None or x["tien_rong"] > -L["no_rong_toi_da"], x["hang"] <= L["hang_toi_da"]]
        # quý 4 năm ngoái ra trước ngày bán muộn nhất thì năm nay nhiều khả năng cũng kịp
        x["kip"] = bool(x["q4"]) and x["q4"][5:] < f"{L['han_bao_cao_q4']:%m-%d}"


def nguoc_dong():
    """(cả sàn, VN-Index, ngày giá, mã đủ thanh khoản, mã giảm từ 20% bị cấm, mã giảm từ 20% đã chấm điểm)"""
    d, vni, ngay = _nen_active()
    lon = {m: x for m, x in d.items() if x["gtgd"] >= L["thanh_khoan"]}
    giam = [m for m in lon if lon[m]["p60"] <= L["giam_60_phien"] and m not in L["theo_doi"]]
    ds = [m for m in giam if not x_cam(lon[m])]
    cham(ds, d)
    return d, vni, ngay, lon, [m for m in giam if m not in ds], ds


def loc_nguoc_dong():
    d, vni, ngay, lon, cam, ds = nguoc_dong()
    nganh = {m: d[m]["nganh"][0] for m in ds}
    xep = sorted(ds, key=lambda m: (-sum(d[m]["dat"]), d[m]["hang"]))
    dau = lambda ok: "✅" if ok else "❌"
    dong = []
    for m in xep:
        x = d[m]
        dong.append([f"**{m}**", x["nganh"][1], f"{sum(x['dat'])}/4", f"{pt(x['p60'], 0)}",
                     f"{dau(x['dat'][0])} " + (f"{'P/B' if nganh[m] == CK else 'P/E'} {so(x['dg'], 1)} so với {so(x['dg_giua'], 1)}" if x["dg"] else "không có P/E"),
                     f"{dau(x['dat'][1])} {pt(x['g9'], 0) if x['g9'] is not None else 'năm trước lỗ hoặc thiếu số'}",
                     "không áp dụng" if nganh[m] == CK else f"{dau(x['dat'][2])} " + ("tiền nhiều hơn nợ" if (x["tien_rong"] or 0) >= 0 else f"{so(-x['tien_rong'], 1)} lần vốn"),
                     f"{dau(x['dat'][3])} hạng {x['hang']}", so(x["gtgd"]), (f"{x['q4'][8:]}/{x['q4'][5:7]}" if x["q4"] else "không rõ"),
                     pt(x["p5"]), so(x["nn20"], 0, True), so(x["gia"]), x["y"]])
    kip = [m for m in xep if d[m]["kip"]]
    yeu = vni["duoi_dinh"] <= L["thi_truong_yeu"]
    chu = f"""# Lọc ngược số đông (nhịp 2 và 3), giá đóng cửa {dt.date.fromisoformat(ngay):%d/%m/%Y}

VN-Index {so(vni['diem'], 2)}, thấp hơn đỉnh một năm {pt(-vni['duoi_dinh'], 1, False)}. {'Thị trường đang đủ yếu để dùng bộ lọc này (ngưỡng 15%).' if yeu else '**Thị trường chưa giảm đủ 15% so với đỉnh: lợi thế của bộ lọc này biến mất, nên giữ tiền mặt.**'}

Từ {len(d)} mã HOSE, còn {len(lon)} mã khớp từ {L['thanh_khoan']} tỷ mỗi phiên, trong đó {len(ds)} mã giảm từ {pt(-L['giam_60_phien'], 0, False)} trở lên sau 60 phiên. Đã bỏ vì thuộc ngân hàng hoặc bất động sản: {', '.join(sorted(cam)) or 'không có'}. Nhóm xếp riêng, chỉ theo dõi: {', '.join(f"{m} (60 phiên {pt(d[m]['p60'], 0)})" for m in L['theo_doi'] if m in d) or 'không có'}.

{bang(['Mã', 'Ngành', 'Đạt', 'Giảm 60 phiên', 'Rẻ hơn chính nó 3 năm', 'Lãi 9 tháng 2026', 'Nợ ròng', 'Thanh khoản (30 mã đầu)', 'Tỷ đồng/phiên', 'BCTC quý 4 năm ngoái ra ngày', '5 phiên gần nhất', 'Khối ngoại 20 phiên (tỷ)', 'Giá', 'Cần để ý'], dong)}

Mã có báo cáo tài chính quý 4 năm ngoái ra trước {L['han_bao_cao_q4'].day}/{L['han_bao_cao_q4'].month}: {', '.join(kip) or '**không mã nào**. Nghĩa là nhóm khó chờ được báo cáo quý 4 để bán. Sự kiện phải là tin ra sớm hơn: ước lãi cả năm, hội nghị tổng kết, nghị quyết HĐQT, chia cổ tức. Chạy `python -m quy ma <MÃ>` để xem tháng 1 năm ngoái công ty đã công bố gì'}.

Cách đọc: 4/4 xem trước; mã trượt "lãi 9 tháng" thì cần lý do rất mạnh. Máy không biết **vì sao** mã bị bán: phải tự kiểm tra kiện tụng, gian lận, nợ quá hạn, mất khách hàng lớn, và dự báo lãi quý 4. Cột 5 phiên và khối ngoại chỉ để tham khảo, thử lại quá khứ không thấy chúng giúp chọn đúng hơn. Ngày ra báo cáo lấy theo ngày VNDirect nhập, có thể lệch một hai ngày."""
    return chu + f"\n\nĐã lưu: {_luu('nguoc-dong', chu)}", {m: d[m] for m in xep}


def x_cam(x):
    return x["nganh"][0] in L["nganh_cam"]


# ---------------------------------------------------------------- nhịp 1
def loc_tet():
    with open(DATA / "nhom-tet.csv", encoding="utf-8") as f:
        nhom = {x["ma"]: x["nhom"] for x in csv.DictReader(f)}
    d, vni, ngay = _nen_active()
    moc = f"{LUAT['lich']['bat_dau'].year}-12-14"  # sóng thường mạnh nhất từ khoảng 13/12
    co, thieu = [], []
    for m in nhom:
        if m not in d:
            continue
        x = d[m]
        i = max((k for k, n in enumerate(x["ngay"]) if n < moc), default=0)
        x["hon"], x["da_chay"], x["cach_dinh"] = x["p20"] - vni["p20"], x["gc"][-1] / x["gc"][i] - 1, x["gc"][-1] / max(x["gc"]) - 1
        (co if x["gtgd"] >= L["thanh_khoan"] else thieu).append(m)
    qua = sorted((m for m in co if d[m]["hon"] > 0), key=lambda m: -d[m]["hon"])
    rot = sorted((m for m in co if d[m]["hon"] <= 0), key=lambda m: -d[m]["hon"])
    hang = lambda m: [f"**{m}**", nhom[m], pt(d[m]["p20"]), pt(d[m]["hon"]).replace("%", " điểm"), pt(d[m]["da_chay"]), pt(d[m]["cach_dinh"]),
                      pt(d[m]["bd"], 2, False), so(d[m]["gia"]), so(d[m]["gtgd"])]
    chu = f"""# Lọc sóng Tết (nhịp 1), giá đóng cửa {dt.date.fromisoformat(ngay):%d/%m/%Y}

VN-Index 20 phiên qua: {pt(vni['p20'])}. Bộ lọc chỉ giữ mã đi lại, du lịch, đồ uống, thực phẩm trên HOSE, khớp từ {L['thanh_khoan']} tỷ mỗi phiên và khỏe hơn VN-Index trong 20 phiên.

**Qua bộ lọc: {len(qua)} mã**

{bang(['Mã', 'Nhóm', '20 phiên', 'Hơn VN-Index', 'Từ giữa tháng 12', 'So với đỉnh 6 tháng', 'Biến động', 'Giá', 'Tỷ đồng/phiên'], [hang(m) for m in qua]) if qua else 'Không có mã nào. Theo luật: giữ tiền mặt cho nhịp 1.'}

Đủ thanh khoản nhưng yếu hơn VN-Index: {', '.join(rot) or 'không có'}. Quá ít thanh khoản: {', '.join(sorted(thieu)) or 'không có'}.

Cách đọc: cột "Từ giữa tháng 12" cho biết sóng đã chạy bao nhiêu trước khi nhóm vào; càng cao thì phần còn lại càng ít. Mã qua lọc vẫn cần một lý do **riêng của công ty**, không phải chỉ "Tết đến". Phải bán hết muộn nhất 15/1."""
    return chu + f"\n\nĐã lưu: {_luu('tet', chu)}", {m: d[m] for m in qua + rot}


BO_LOC = {"co-dinh": loc_co_dinh, "tet": loc_tet, "nguoc-dong": loc_nguoc_dong}
