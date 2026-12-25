"""Thử một rổ cố định: beta, CAPM, VaR 99% một ngày, tương quan, tháng tệ nhất."""
import re

from . import nguon as ng_
from .luat import LUAT, bang, ng, pt, so, tr
from .tinh import beta, capm, loi_suat, loi_suat_ro, phan_vi, thieu_hut, tuong_quan, var_lich_su

C, V = LUAT["capm"], LUAT["von"]


def rf_nam():
    """Lãi suất phi rủi ro đã trừ phần bù vỡ nợ quốc gia, vì ERP Việt Nam đã gồm rủi ro quốc gia."""
    return C["loi_suat_10_nam"] - C["chenh_vo_no"]


def doc_ro(ds):
    """['FPT=800', 'VNM=40tr'] -> {mã: số cổ phiếu}; 40tr nghĩa là mua khoảng 40 triệu."""
    ro = {}
    for x in ds:
        m = re.fullmatch(r"([A-Za-z0-9]{3})=([\d.,]+)(tr)?", x.strip())
        if not m:
            raise SystemExit(f"Không hiểu '{x}'. Viết kiểu FPT=800 (số cổ phiếu) hoặc FPT=40tr (số tiền).")
        ma, s = m.group(1).upper(), float(m.group(2).replace(".", "").replace(",", "."))
        if m.group(3):
            gia = ng_.gia_lich_su(ma)[-1]["dong_cua"]
            s = s * 1e6 / (1 + LUAT["phi"]["mua"]) / gia // LUAT["phi"]["lo"] * LUAT["phi"]["lo"]
        ro[ma] = int(s)
    return ro


def tinh_ro(ro, gia=None):
    """Trả về dict số liệu của rổ. gia: giá mua mỗi mã; bỏ trống thì lấy giá đóng cửa gần nhất."""
    for m in ro:
        if not (ng_.DATA / "gia" / f"{m}.csv").exists():
            ng_.luu_gia(m)
    ngay, g = ng_.khop_ngay(list(ro), LUAT["loc"]["gia_tu"])
    gia = gia or {m: ng_.doc_gia(m)[-1]["dong_cua"] for m in ro}
    r = {m: loi_suat(v) for m, v in g.items()}
    tien = {m: ro[m] * gia[m] for m in ro}
    tong = sum(tien.values())
    w = {m: t / tong for m, t in tien.items()}
    rr = loi_suat_ro(w, r)
    b = {m: beta(r[m], r["VNINDEX"]) for m in ro}
    p = LUAT["rui_ro"]["var_xac_suat"]
    gr = [1.0]
    for x in rr:
        gr.append(gr[-1] * (1 + x))
    thang = [gr[i] / gr[i - 21] - 1 for i in range(21, len(gr))]
    xau = sorted(range(len(rr)), key=lambda i: rr[i])[:8]
    cap = sorted(((tuong_quan(r[a][-250:], r[c][-250:]), a, c) for a in ro for c in ro if a < c), reverse=True)
    return dict(ngay=ngay, n=len(rr), gia=gia, tien=tien, tong=tong, w=w, beta=b, beta_ro=sum(w[m] * b[m] for m in ro), beta_kiem=beta(rr, r["VNINDEX"]),
                var=var_lich_su(rr, tong, p), var_pt=-phan_vi(rr, p), es=thieu_hut(rr, tong, p), var_le={m: var_lich_su(r[m], tien[m], p) for m in ro},
                xau=[(ngay[i + 1], rr[i], r["VNINDEX"][i], min(ro, key=lambda m: w[m] * r[m][i])) for i in xau], thu8=sorted(rr)[7], thu9=sorted(rr)[8],
                thang_xau=min(thang), thang_5=phan_vi(thang, 0.05), cap=cap, r=r, rr=rr)


def in_ro(ro):
    k = tinh_ro(ro)
    nganh, v30 = ng_.nganh(), set(ng_.vn30())
    rf, erp, ky = rf_nam(), C["phan_bu_rui_ro"], C["so_ngay"] / 365
    phi = k["tong"] * LUAT["phi"]["mua"]
    dem = {}
    for m in ro:
        dem.setdefault(nganh.get(m, ("", "?"))[1], []).append(m)
    luat = [(len(ro) >= V["co_dinh_so_ma"], f"ít nhất {V['co_dinh_so_ma']} mã: đang {len(ro)}"), (all(m in v30 for m in ro), "đều thuộc VN30"),
            (k["tong"] + phi <= V["co_dinh"], f"tổng gồm phí không quá {tr(V['co_dinh'], 0)} triệu: {tr(k['tong'] + phi)}"),
            (all(V["co_dinh_ma_it_nhat"] <= t <= V["co_dinh_ma_nhieu_nhat"] for t in k["tien"].values()), f"mỗi mã {tr(V['co_dinh_ma_it_nhat'], 0)} tới {tr(V['co_dinh_ma_nhieu_nhat'], 0)} triệu"),
            (max(len(x) for x in dem.values()) <= LUAT["rui_ro"]["toi_da_moi_nganh"], f"không quá {LUAT['rui_ro']['toi_da_moi_nganh']} mã một ngành"),
            (all(nganh.get(m, ("",))[0] not in LUAT["loc"]["nganh_cam"] for m in ro), "không có ngân hàng, bất động sản")]
    dong = [[f"**{m}**", nganh.get(m, ("", "?"))[1], so(ro[m]), so(k["gia"][m]), tr(k["tien"][m]), pt(k["w"][m], 1, False), so(k["beta"][m], 2),
             pt(capm(k["beta"][m], rf, erp), 1, False), tr(k["var_le"][m], 2)] for m in ro]
    er = capm(k["beta_ro"], rf, erp)
    a, b, c = k["cap"][0] if k["cap"] else (0, "–", "–")
    lo23 = LUAT["rui_ro"]["lo_toi_da"] - 6 * LUAT["rui_ro"]["lo_du_phong_moi_ma"]
    return f"""# Thử rổ cố định, giá đóng cửa {ng(k['ngay'][-1])}/{k['ngay'][-1][:4]}

{bang(['Mã', 'Ngành', 'Số lượng', 'Giá', 'Triệu đồng', 'Tỷ trọng', 'Beta', 'Kỳ vọng CAPM/năm', 'VaR riêng (triệu)'], dong)}

## Luật của nhóm và của đề
{chr(10).join(('- ✅ ' if ok else '- ❌ ') + t for ok, t in luat)}

## Rủi ro của cả rổ
- **Beta {so(k['beta_ro'], 2)}** (tính lại bằng lợi suất rổ: {so(k['beta_kiem'], 2)}): VN-Index giảm 1% thì rổ thường giảm khoảng {so(k['beta_ro'], 2)}%.
- **VaR 99% một ngày: {tr(k['var'], 2)} triệu ({pt(k['var_pt'], 2, False)})**, tính trên {k['n']} lợi suất ngày từ đầu 2024. Cứ 100 phiên thì khoảng 1 phiên lỗ hơn mức này; phiên đó lỗ trung bình {tr(k['es'], 2)} triệu.
- Tự kiểm: ngày xấu thứ 8 là {pt(k['thu8'], 2)}, thứ 9 là {pt(k['thu9'], 2)}; VaR phải nằm giữa hai số này.
- Cộng VaR riêng từng mã được {tr(sum(k['var_le'].values()), 2)} triệu, cả rổ chỉ {tr(k['var'], 2)} triệu: đa dạng hóa bớt được {pt(1 - k['var'] / sum(k['var_le'].values()), 0, False)}.
- Một tháng (21 phiên) tệ nhất từ 2024: {pt(k['thang_xau'])}, tức {tr(k['thang_xau'] * k['tong'], 0)} triệu. Cứ 20 tháng thì 1 tháng tệ hơn {pt(k['thang_5'])}.
- Phần cố định chỉ được giảm tối đa khoảng {pt(lo23 / k['tong'], 1, False)} ({tr(lo23, 0)} triệu) nếu cả 6 mã active cùng bị cắt, thì quỹ mới còn trong trần lỗ 50 triệu.
- Hai mã đi cùng nhau nhất: {b} và {c}, tương quan {so(a, 2)}{' ⚠️ trên ngưỡng 0,70' if a > LUAT['rui_ro']['tuong_quan_canh_bao'] else ''}.

## Lợi nhuận kỳ vọng theo CAPM
Rf = {pt(C['loi_suat_10_nam'], 2, False)} − {pt(C['chenh_vo_no'], 2, False)} = {pt(rf, 2, False)}; phần bù rủi ro {pt(erp, 2, False)}; thị trường kỳ vọng {pt(rf + erp, 2, False)}/năm.
Rổ: {pt(rf, 2, False)} + {so(k['beta_ro'], 2)} × {pt(erp, 2, False)} = **{pt(er, 2, False)}/năm**, tức {pt(er * ky, 2, False)} cho {C['so_ngay']} ngày, khoảng {tr(er * ky * k['tong'], 2)} triệu.

## 8 ngày xấu nhất ({LUAT['nhom']['data2']} tìm nguyên nhân từng ngày cho báo cáo)
{bang(['Ngày', 'Rổ', 'VN-Index', 'Mã kéo xuống nhiều nhất'], [[f"{ng(n)}/{n[:4]}", pt(x, 2), pt(y, 2), m] for n, x, y, m in k['xau']])}"""
