"""Sổ lệnh, vị thế, và các chốt chặn rủi ro. Sổ gốc là data/lenh.csv."""
import csv
import datetime as dt
import statistics as st

from . import nguon as ng_
from .luat import DATA, LUAT, bang, bay_gio, cong_phien, hom_nay, la_phien, ng, pt, so, tr
from .tinh import beta, loi_suat, tuong_quan

COT = ["ngay", "gio", "phan", "nhip", "ma", "chieu", "so_luong", "gia", "phi", "nguoi", "ly_do", "bang_chung"]
SO_LENH = DATA / "lenh.csv"
V, R, P = LUAT["von"], LUAT["rui_ro"], LUAT["phi"]


def doc_lenh(tep=None):
    tep = tep or SO_LENH
    if not tep.exists():
        return []
    with open(tep, encoding="utf-8-sig") as f:
        ds = []
        for x in csv.DictReader(f):
            if not x.get("ma"):
                continue
            x = {k: (v or "").strip() for k, v in x.items() if k}
            x.update(ma=x["ma"].upper(), chieu=x["chieu"].upper(), so_luong=int(float(x["so_luong"])), gia=float(x["gia"]),
                     phi=float(x["phi"] or 0), nhip=int(x["nhip"] or 0), ngay=dt.date.fromisoformat(x["ngay"]))
            ds.append(x)
    return sorted(ds, key=lambda x: (x["ngay"], x["gio"]))


def ghi_lenh(x, tep=None):
    tep = tep or SO_LENH
    moi = not tep.exists()
    with open(tep, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COT)
        if moi:
            w.writeheader()
        w.writerow({k: x.get(k, "") for k in COT})


def vi_the(lenh):
    """Gom sổ lệnh thành vị thế. Cùng một mã ở phần cố định và phần active được theo dõi riêng."""
    vt = {}
    for x in lenh:
        v = vt.setdefault((x["phan"], x["nhip"], x["ma"]), dict(sl=0, von=0.0, chot=0.0, tien_mua=0.0, sl_mua=0, ngay=None, ban=None))
        if x["chieu"] == "MUA":
            v["sl"] += x["so_luong"]
            v["von"] += x["so_luong"] * x["gia"] + x["phi"]
            v["tien_mua"] += x["so_luong"] * x["gia"]
            v["sl_mua"] += x["so_luong"]
            v["ngay"] = v["ngay"] or x["ngay"]
        elif x["chieu"] in ("BAN", "BÁN"):
            phan = x["so_luong"] / v["sl"] if v["sl"] else 0
            v["chot"] += x["so_luong"] * x["gia"] - x["phi"] - v["von"] * phan
            v["von"] *= 1 - phan
            v["sl"] -= x["so_luong"]
            v["ban"] = x["ngay"]
        elif x["chieu"] == "CO-TUC":  # so_luong = số cổ phiếu được hưởng, gia = tiền mỗi cổ phiếu
            v["chot"] += x["so_luong"] * x["gia"]
    for v in vt.values():
        v["gia_mua"] = v["tien_mua"] / v["sl_mua"] if v["sl_mua"] else 0
        v["cat"] = v["gia_mua"] * (1 - R["cat_lo"])
    return vt


def tien_mat(lenh):
    t = V["tong"]
    for x in lenh:
        gt = x["so_luong"] * x["gia"]
        t += -gt - x["phi"] if x["chieu"] == "MUA" else gt if x["chieu"] == "CO-TUC" else gt - x["phi"]
    return t


def gia_kem_gio(mas):
    """{mã: {gia, ngay, luc, nguon}}: giá khớp mới nhất; không được thì giá đóng cửa gần nhất."""
    mas = sorted(set(mas))
    kq = ng_.gia_song(mas) if mas else {}
    for m in mas:
        if m not in kq:
            try:
                x = ng_.gia_lich_su(m)[-1]
            except (ng_.KhongCoMang, IndexError):
                x = ng_.doc_gia(m)[-1]
            kq[m] = dict(gia=x["dong_cua"], ngay=x["ngay"], luc="14:45", nguon="giá đóng cửa")
    return kq


def mo_ta_gia(kq):
    nhom = {}
    for m, x in sorted(kq.items()):
        nhom.setdefault(f"{x['nguon']}{' lúc ' + x['luc'] if x['luc'] else ''} ngày {ng(dt.date.fromisoformat(x['ngay']))}", []).append(m)
    return "; ".join(f"{', '.join(v)}: {k}" for k, v in nhom.items()) or "chưa có mã nào"


def gia_cho(mas):
    kq = gia_kem_gio(mas)
    return {m: x["gia"] for m, x in kq.items()}, mo_ta_gia(kq)


def phut_khop_lenh(tu, den):
    """Số phút có khớp lệnh giữa hai giờ 'HH:MM' trong ngày (9:15 tới 11:30 và 13:00 tới 14:45)."""
    s = lambda x: int(x[:2]) * 60 + int(x[3:5])
    a, b = s(tu), s(den)
    return sum(max(0, min(b, c) - max(a, d)) for d, c in ((555, 690), (780, 885)))


def gia_cu(kq, luc):
    """Mã nào chưa có giá của phiên hôm nay, hoặc giá chậm quá 20 phút. Trước 9:15 và ngày nghỉ thì giá phiên trước là đúng."""
    if not la_phien(luc.date()) or f"{luc:%H:%M}" < "09:20":
        return []
    return [m for m, x in sorted(kq.items()) if x["ngay"] != str(luc.date()) or (x["luc"] and phut_khop_lenh(x["luc"], f"{luc:%H:%M}") > 20)]


def tinh_trang(lenh, gia):
    vt = vi_the(lenh)
    mo = {k: v for k, v in vt.items() if v["sl"] > 0}
    cd = sum(v["sl"] * gia[k[2]] for k, v in mo.items() if k[0] == "co-dinh")
    ac = sum(v["sl"] * gia[k[2]] for k, v in mo.items() if k[0] == "active")
    tm = tien_mat(lenh)
    tong = tm + cd + ac
    # Kịch bản xấu: mọi mã active cùng bị cắt ở mức trung bình thực tế −9% (gồm trượt giá)
    xau = tong + sum(min(0.0, v["sl"] * v["gia_mua"] * 0.91 - v["sl"] * gia[k[2]]) for k, v in mo.items() if k[0] == "active")
    return dict(vt=vt, mo=mo, co_dinh=cd, active=ac, tien=tm, tong=tong, lai=tong - V["tong"], xau=xau - V["tong"])


# ---------------------------------------------------------------- luật
def _nganh(ma):
    return ng_.nganh().get(ma, ("", "chưa rõ ngành"))


def kiem_tra(lenh=None):
    """Soát toàn bộ sổ lệnh theo luat.toml. Trả về danh sách lỗi (rỗng = sạch)."""
    lenh = doc_lenh() if lenh is None else lenh
    loi, v30 = [], set(ng_.vn30()) if any(x["phan"] == "co-dinh" for x in lenh) else set()
    bd, kt = LUAT["lich"]["bat_dau"], LUAT["lich"]["ket_thuc"]
    dang, da_cat = {}, set()
    for i, x in enumerate(lenh, 1):
        t = f"Dòng {i} ({x['chieu']} {x['ma']} {ng(x['ngay'])}): "
        gt = x["so_luong"] * x["gia"]
        if x["phan"] not in ("co-dinh", "active"):
            loi.append(t + "cột phan phải là co-dinh hoặc active")
        if not la_phien(x["ngay"]) or not bd <= x["ngay"] <= kt:
            loi.append(t + "ngày này không phải phiên giao dịch trong khung 28/12 tới 28/1")
        if x["chieu"] == "CO-TUC":
            continue
        if x["so_luong"] % P["lo"]:
            loi.append(t + f"khối lượng phải chia hết cho {P['lo']}")
        if not x["ly_do"]:
            loi.append(t + "thiếu lý do")
        if x["phan"] == "co-dinh":
            if x["chieu"] != "MUA":
                loi.append(t + "đề không cho bán danh mục cố định")
            if x["ngay"] != bd:
                loi.append(t + "danh mục cố định phải mua đúng 28/12")
            if x["ma"] not in v30:
                loi.append(t + "không thuộc VN30")
        nganh = _nganh(x["ma"])
        if x["chieu"] == "MUA":
            if x["ma"] in LUAT["loc"]["theo_doi"]:
                loi.append(t + "nhóm đang chỉ theo dõi mã này, muốn mua phải đưa ra họp trước")
            elif nganh[0] in LUAT["loc"]["nganh_cam"] and not (x["ma"] in LUAT["loc"]["ngoai_le"] and x["nhip"] == 3):
                loi.append(t + f"ngành {nganh[1].lower()} bị cấm")
            if x["phan"] == "active":
                n = LUAT["nhip"].get(str(x["nhip"]))
                if not n:
                    loi.append(t + "lệnh active phải ghi nhịp 1, 2 hoặc 3")
                elif x["ngay"] != n["mua"]:
                    loi.append(t + f"nhịp {x['nhip']} chỉ mua ngày {ng(n['mua'])}")
                if gt + x["phi"] > V["moi_ma_active"] * 1.02:
                    loi.append(t + f"{tr(gt)} triệu, quá mức {tr(V['moi_ma_active'], 0)} triệu mỗi mã")
                if x["ma"] in da_cat:
                    loi.append(t + "mã đã cắt lỗ, luật không cho mua lại")
            dang.setdefault(nganh[1], set()).add(x["ma"])
        else:
            v = vi_the(lenh[:i - 1]).get((x["phan"], x["nhip"], x["ma"]))
            if not v or v["sl"] < x["so_luong"]:
                loi.append(t + "bán nhiều hơn số đang giữ")
            elif x["gia"] <= v["cat"]:
                da_cat.add(x["ma"])
            if x["phan"] == "active" and str(x["nhip"]) in LUAT["nhip"] and x["ngay"] > LUAT["nhip"][str(x["nhip"])]["ban_muon_nhat"]:
                loi.append(t + "bán sau hạn của nhịp")
    vt = vi_the(lenh)
    cd = {k[2]: v for k, v in vt.items() if k[0] == "co-dinh"}
    if cd:
        tong = sum(v["von"] for v in cd.values())
        if len(cd) < V["co_dinh_so_ma"]:
            loi.append(f"Danh mục cố định mới có {len(cd)} mã, đề cần ít nhất {V['co_dinh_so_ma']}")
        if tong > V["co_dinh"]:
            loi.append(f"Danh mục cố định {tr(tong)} triệu, quá {tr(V['co_dinh'], 0)} triệu")
        for m, v in cd.items():
            if not V["co_dinh_ma_it_nhat"] <= v["von"] <= V["co_dinh_ma_nhieu_nhat"] * 1.01:
                loi.append(f"{m} cố định {tr(v['von'])} triệu, ngoài khoảng {tr(V['co_dinh_ma_it_nhat'], 0)} tới {tr(V['co_dinh_ma_nhieu_nhat'], 0)} triệu")
    for n in LUAT["nhip"]:
        ms = {k[2] for k in vt if k[0] == "active" and k[1] == int(n)}
        if len(ms) > 2:
            loi.append(f"Nhịp {n} có {len(ms)} mã, luật tối đa 2")
    mo = {}
    for k, v in vt.items():
        if v["sl"] > 0:
            mo.setdefault(_nganh(k[2])[1], set()).add(k[2])
    for n, ms in mo.items():
        if len(ms) > R["toi_da_moi_nganh"]:
            loi.append(f"Ngành {n} đang có {len(ms)} mã ({', '.join(sorted(ms))}), luật tối đa {R['toi_da_moi_nganh']}")
    if tien_mat(lenh) < 0:
        loi.append("Tiền mặt âm: sổ lệnh có dòng sai")
    return loi


def thu_lenh(ma, sl, gia, phan="active", nhip=0):
    """Bảng số liệu trước khi mua: danh mục đổi ra sao (data1), sai thì mất bao nhiêu (data2)."""
    ma, lenh = ma.upper(), doc_lenh()
    phi = round(sl * gia * P["mua"])
    x = dict(ngay=LUAT["lich"]["bat_dau"] if phan == "co-dinh" else LUAT["nhip"].get(str(nhip), {}).get("mua", hom_nay()), gio="", phan=phan,
             nhip=nhip, ma=ma, chieu="MUA", so_luong=sl, gia=float(gia), phi=phi, nguoi="", ly_do="thử", bang_chung="")
    truoc, sau = set(kiem_tra(lenh)), [l for l in kiem_tra(lenh + [x])]
    loi = [l for l in sau if l not in truoc and not (phan == "co-dinh" and l.startswith("Danh mục cố định mới có"))]
    cu = [k[2] for k, v in vi_the(lenh).items() if v["sl"] > 0]
    gia_nay, nguon = gia_cho(set(cu) | {ma})
    a, b = tinh_trang(lenh, gia_nay), tinh_trang(lenh + [x], {**gia_nay, ma: float(gia)})
    mas = sorted(set(cu) | {ma})
    _, g = ng_.khop_ngay(mas)
    r = {m: loi_suat(v) for m, v in g.items()}
    bt = {m: beta(r[m], r["VNINDEX"]) for m in mas}
    gt = lambda tt, dk=lambda k: True: {m: sum(v["sl"] * (gia_nay.get(m, gia)) for k, v in tt["mo"].items() if k[2] == m and dk(k)) for m in mas}
    beta_quy = lambda tt: sum(bt[m] * v for m, v in gt(tt).items()) / tt["tong"]
    tq = sorted(((tuong_quan(r[ma][-60:], r[m][-60:]), m) for m in cu if m != ma), reverse=True)
    nganh = _nganh(ma)
    cung = sorted({m for m in cu if _nganh(m)[1] == nganh[1] and m != ma})
    ty = sum(v for m, v in gt(b).items() if _nganh(m)[1] == nganh[1]) / b["tong"]
    von = sl * gia + phi
    active = [v for k, v in b["mo"].items() if k[0] == "active"]
    het = sum(v["tien_mua"] for v in active) * 0.09 + 0  # mỗi mã mất 9% khi cắt thực tế
    dong = [["Số tiền", f"{tr(von, 2)} triệu gồm phí {so(phi)} đồng"], ["Tiền mặt còn lại", f"{tr(b['tien'], 1)} triệu"],
            ["Ngành", f"{nganh[1]}: {pt(ty, 1, False)} quỹ, đang có thêm {', '.join(cung) or 'chưa mã nào'}"],
            ["Beta cả quỹ", f"{so(beta_quy(a), 2)} → **{so(beta_quy(b), 2)}** (beta của {ma}: {so(bt[ma], 2)})"],
            ["Đi cùng chiều nhất với", f"{tq[0][1]}, tương quan 60 phiên {so(tq[0][0], 2)}" + (" ⚠️ gần như mua thêm mã cũ" if tq[0][0] > R["tuong_quan_canh_bao"] else "") if tq else "chưa có mã nào trong quỹ"],
            ["Ngày xấu nhất một năm qua", pt(min(r[ma][-250:]))], ["Số phiên sát sàn một năm qua", f"{sum(y <= -0.065 for y in r[ma][-250:])}/250"]]
    if phan == "active":
        dong += [["Điểm cắt −7%", f"**{so(gia * (1 - R['cat_lo']))} đồng**, mất {tr(sl * gia * R['cat_lo'], 1)} triệu trên giấy, tính dư {tr(R['lo_du_phong_moi_ma'], 1)} triệu"],
                 ["Mọi mã active cùng bị cắt", f"mất thêm khoảng {tr(het, 1)} triệu"]]
    dau = "### ✅ Đúng luật" if not loi else "### ❌ Vướng luật\n" + "\n".join("- " + l.split("): ", 1)[-1] for l in loi)
    return f"# Thử lệnh: mua {so(sl)} {ma} giá {so(gia)} ({'cố định' if phan == 'co-dinh' else f'active nhịp {nhip}'})\n\n{dau}\n\n{bang(['Mục', 'Kết quả'], dong)}\n\nGiá các mã đang giữ lấy từ {nguon}. Đúng luật không có nghĩa là nên mua: {LUAT['nhom']['pm']} quyết ở cuộc họp.", loi


# ---------------------------------------------------------------- kiểm tra 14:15
def lay_gia(lenh, luc, tay=None):
    """Giá các mã đang giữ. tay: giá người dùng đọc từ bảng điện, thay cho giá lấy trên mạng."""
    kq = gia_kem_gio({k[2] for k, v in vi_the(lenh).items() if v["sl"] > 0})
    for m, g in (tay or {}).items():
        if m in kq:
            kq[m] = dict(gia=g, ngay=str(luc.date()), luc=f"{luc:%H:%M}", nguon="đọc từ bảng điện")
    return kq


def rui_ro(lenh=None, gia=None, luc=None, tay=None, kq=None):
    """gia: dùng thẳng các giá này (để thử). kq: kết quả lay_gia đã có sẵn, khỏi lấy lại."""
    lenh = doc_lenh() if lenh is None else lenh
    luc = luc or bay_gio()
    if not lenh:
        return "RỦI RO: quỹ chưa có lệnh nào, 500 triệu tiền mặt.", []
    nguon, cu = "giá nhập tay", []
    if gia is None:
        kq = kq or lay_gia(lenh, luc, tay)
        gia, nguon, cu = {m: x["gia"] for m, x in kq.items()}, mo_ta_gia(kq), gia_cu(kq, luc)
    t = tinh_trang(lenh, gia)
    hd, dong, doc_truoc = [], [], []
    for (phan, nhip, ma), v in sorted(t["mo"].items(), key=lambda kv: (kv[0][0] != "active", kv[0][1], kv[0][2])):
        g = gia[ma]
        lai = g / v["gia_mua"] - 1
        if phan == "co-dinh":
            dong.append([ma, "cố định", so(v["sl"]), so(v["gia_mua"]), so(g), pt(lai), "không được bán", ""])
            continue
        cach, han = g / v["cat"] - 1, LUAT["nhip"][str(nhip)]["ban_muon_nhat"]
        duoc_ban = cong_phien(v["ngay"], P["cho_ban_phien"])
        tt = ""
        if ma in cu:  # giá cũ thì không ra lệnh cắt, chỉ nhắc đọc mã nguy hiểm trước
            tt = "⚪ GIÁ CŨ, chưa kết luận được"
            if cach <= R["gan_cat"]:
                doc_truoc.append(ma)
        elif g <= v["cat"]:
            if luc.date() < duoc_ban:
                tt = f"🔴 CẮT, nhưng tới {ng(duoc_ban)} mới bán được"
                hd.append(f"CẮT {ma} ngay khi bán được ({ng(duoc_ban)})")
            else:
                tt = "🔴 CẮT NGAY"
                hd.append(f"CẮT {ma}: bán hết {so(v['sl'])} cổ phiếu trước 14:45")
        elif cach <= R["gan_cat"]:
            tt = "🟠 gần điểm cắt"
        if luc.date() >= han:
            tt += " ⏰ hết hạn nhịp hôm nay"
            hd.append(f"BÁN HẾT {ma}: hạn cuối của nhịp {nhip} là {ng(han)}")
        elif (han - luc.date()).days <= 3:
            tt += f" ⏰ hạn bán {ng(han)}"
        dong.append([ma, f"nhịp {nhip}", so(v["sl"]), so(v["gia_mua"]), so(g), pt(lai), f"{so(v['cat'])} ({'còn ' + pt(cach, 1, False) if cach > 0 else 'đã thủng'})", tt or "🟢"])
    if t["lai"] <= -R["cau_dao"] and not cu:
        hd.insert(0, f"DỪNG: cả quỹ lỗ {tr(-t['lai'])} triệu, chạm mốc dừng {tr(R['cau_dao'], 0)} triệu. Bán hết active, hủy các nhịp sau, họp trong 24 giờ")
    dung = max(0, -t["lai"]) / R["lo_toi_da"]
    vach = "█" * round(dung * 20) + "░" * (20 - round(min(dung, 1) * 20))
    if cu:
        them = f", đọc {', '.join(doc_truoc)} trước vì giá cũ đã sát hoặc dưới điểm cắt" if doc_truoc else ""
        them += f". Theo giá cũ thì quỹ đang lỗ {tr(-t['lai'])} triệu, quá mốc dừng" if t["lai"] <= -R["cau_dao"] else ""
        hd.insert(0, f"CHƯA BIẾT: giá của {', '.join(cu)} đang cũ, phải nhìn bảng điện{them}")
    lenh_dan = " · ".join(hd) if hd else "không phải làm gì"
    canh = f"""
> ⚠️ **Giá của {', '.join(cu)} không phải giá lúc này. CHƯA ĐƯỢC KẾT LUẬN.**
> Mở bảng điện, đọc giá rồi chạy lại: `python -m quy rui-ro {' '.join(m + '=...' for m in cu)}`
""" if cu else ""
    chu = f"""# Rủi ro lúc {luc:%H:%M} ngày {ng(luc.date())}
{canh}
**Cả quỹ {tr(t['tong'])} triệu ({tr(t['lai'], 1, True)} triệu, {pt(t['lai'] / V['tong'])}).** Cố định {tr(t['co_dinh'])}, active {tr(t['active'])}, tiền mặt {tr(t['tien'])} triệu.

Ngân sách lỗ 50 triệu: `{vach}` đã dùng {pt(dung, 0, False)}. Còn {tr(R['cau_dao'] + min(0, t['lai']))} triệu tới mốc dừng. Nếu mọi mã active cùng bị cắt: {tr(t['xau'], 1, True)} triệu.

{bang(['Mã', 'Phần', 'Số lượng', 'Giá mua', 'Giá nay', 'Lãi lỗ', 'Điểm cắt', 'Tình trạng'], dong)}

Tin dán vào nhóm:

```
RỦI RO {luc:%H:%M} {ng(luc.date())} | Quỹ {tr(t['tong'])}tr ({tr(t['lai'], 1, True)}tr) | Còn {tr(R['cau_dao'] + min(0, t['lai']))}tr tới mốc dừng | Việc cần làm: {lenh_dan}
```

Giá: {nguon}."""
    return chu, hd


# ---------------------------------------------------------------- chốt ngày
GIA_TRI = DATA / "gia-tri.csv"
COT_GT = ["ngay", "co_dinh", "active", "tien_mat", "tong", "vnindex"]


def doc_gia_tri():
    if not GIA_TRI.exists():
        return []
    with open(GIA_TRI, encoding="utf-8") as f:
        return [{k: (v if k == "ngay" else float(v)) for k, v in x.items()} for x in csv.DictReader(f)]


def chot(ngay=None):
    """Ghi giá trị cuối ngày vào data/gia-tri.csv bằng giá đóng cửa. Chạy lại bao nhiêu lần cũng được."""
    ngay = ngay or hom_nay()
    lenh = [x for x in doc_lenh() if x["ngay"] <= ngay]
    vni = {x["ngay"]: x["dong_cua"] for x in ng_.gia_lich_su("VNINDEX", giu=60)}
    if str(ngay) not in vni:
        return f"Chưa có giá đóng cửa ngày {ng(ngay)}. Chạy lại sau 15:30, hoặc hôm nay không có phiên."
    gia = {}
    for m in {k[2] for k, v in vi_the(lenh).items() if v["sl"] > 0}:
        gia[m] = [x["dong_cua"] for x in ng_.gia_lich_su(m, giu=60) if x["ngay"] <= str(ngay)][-1]
    t = tinh_trang(lenh, gia)
    cu = [x for x in doc_gia_tri() if x["ngay"] != str(ngay)]
    cu.append(dict(ngay=str(ngay), co_dinh=t["co_dinh"], active=t["active"], tien_mat=t["tien"], tong=t["tong"], vnindex=vni[str(ngay)]))
    cu.sort(key=lambda x: x["ngay"])
    with open(GIA_TRI, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COT_GT)
        w.writeheader()
        for x in cu:
            w.writerow({k: (v if k == "ngay" else round(v, 2)) for k, v in x.items()})
    goc = goc_vnindex(vni)
    truoc = [x for x in cu if x["ngay"] < str(ngay)]
    hom = t["tong"] - (truoc[-1]["tong"] if truoc else V["tong"])
    khac = f" | VN-Index từ {ng(LUAT['lich']['bat_dau'])}: {pt(vni[str(ngay)] / goc - 1)}" if goc else ""
    return f"""Đã ghi data/gia-tri.csv.

```
KẾT QUẢ {ng(ngay)} | Quỹ {tr(t['tong'])}tr | Hôm nay {tr(hom, 1, True)}tr | Từ đầu {tr(t['lai'], 1, True)}tr ({pt(t['lai'] / V['tong'])}){khac} | Tiền mặt {tr(t['tien'], 0)}tr
```"""


def goc_vnindex(vni):
    """VN-Index đóng cửa phiên liền trước ngày bắt đầu: mốc so sánh công bằng vì quỹ mua trong phiên 28/12."""
    n = [k for k in sorted(vni) if k < str(LUAT["lich"]["bat_dau"])]
    return vni[n[-1]] if n and str(LUAT["lich"]["bat_dau"]) <= max(vni) else None
