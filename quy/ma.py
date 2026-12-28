"""Bảng số liệu một mã: thứ mà người viết hồ sơ và người phản biện cùng nhìn."""
import statistics as st

from . import nguon as ng_
from .luat import GOC, LUAT, bang, hom_nay, ng, pt, so
from .tinh import beta, loi_suat, phan_vi, rsi, tuong_quan


def bang_ma(ma):
    ma = ma.upper()
    nganh = ng_.nganh().get(ma, ("", "chưa rõ ngành"))
    ck = nganh[0] in ("8300", "8700")
    v = ng_.nhieu(lambda f: f[1](), [
        ("gia", lambda: ng_.gia_lich_su(ma)), ("vni", lambda: ng_.gia_lich_su("VNINDEX")),
        ("pe", lambda: ng_.dinh_gia_lich_su(ma)), ("pb", lambda: ng_.dinh_gia_lich_su(ma, "PRICE_TO_BOOK")),
        ("cs", lambda: ng_.chi_so(ma)), ("bc", lambda: ng_.bao_cao_quy(ma)), ("nn", lambda: ng_.khoi_ngoai(ma)),
        ("td", lambda: ng_.tu_doanh(ma)), ("tin", lambda: ng_.cong_bo(ma)), ("tin1", lambda: ng_.cong_bo_thang_1_nam_ngoai(ma))])
    v = {k[0]: x for k, x in v.items()}
    g = v["gia"]
    if not g:
        raise ValueError(f"Không có dữ liệu của {ma}")
    gm, vni = [x["dieu_chinh"] for x in g], {x["ngay"]: x["dieu_chinh"] for x in v["vni"]}
    chung = [x for x in g if x["ngay"] in vni]
    r, rm = loi_suat([x["dieu_chinh"] for x in chung]), loi_suat([vni[x["ngay"]] for x in chung])
    r1 = loi_suat(gm)[-250:]
    k = lambda n: pt(gm[-1] / gm[-1 - n] - 1) if len(gm) > n else "–"
    vm = list(vni.values())
    kv = lambda n: pt(vm[-1] / vm[-1 - n] - 1)
    ra = [f"# {ma}: số liệu tới phiên {ng(g[-1]['ngay'])}/{g[-1]['ngay'][:4]}", f"Ngành: {nganh[1]}. Giá đóng cửa **{so(g[-1]['dong_cua'])} đồng**."]
    canh = []
    if ma in LUAT["loc"]["theo_doi"]:
        canh.append(f"nhóm xếp riêng, không coi là {nganh[1].lower()}, và chỉ theo dõi, chưa mua (docs/1 mục 1.6)")
    elif nganh[0] in LUAT["loc"]["nganh_cam"]:
        canh.append("thuộc ngành nhóm không mua (ngân hàng, bất động sản)" + (", chỉ xét ở nhịp 3 theo hai điều kiện ở docs/1 mục 1.6" if ma in LUAT["loc"]["ngoai_le"] else ""))
    gt = st.fmean(x["gtgd"] for x in g[-20:]) / 1e9
    if gt < LUAT["loc"]["thanh_khoan"]:
        canh.append(f"thanh khoản {so(gt)} tỷ/phiên, dưới ngưỡng {LUAT['loc']['thanh_khoan']} tỷ")
    if canh:
        ra.append("**Vướng luật:** " + "; ".join(canh) + ".")

    ra += ["\n## Giá và dao động", bang(["", ma, "VN-Index"], [
        ["5 phiên", k(5), kv(5)], ["20 phiên", k(20), kv(20)], ["60 phiên", k(60), kv(60)],
        ["So với đỉnh 1 năm", pt(gm[-1] / max(gm[-250:]) - 1), pt(vm[-1] / max(vm[-250:]) - 1)],
        ["So với đáy 1 năm", pt(gm[-1] / min(gm[-250:]) - 1), pt(vm[-1] / min(vm[-250:]) - 1)],
        ["So với trung bình 20 / 50 phiên", f"{pt(gm[-1] / st.fmean(gm[-20:]) - 1)} / {pt(gm[-1] / st.fmean(gm[-50:]) - 1)}", f"{pt(vm[-1] / st.fmean(vm[-20:]) - 1)} / {pt(vm[-1] / st.fmean(vm[-50:]) - 1)}"],
        ["RSI 14 phiên", so(rsi(gm[-200:])), so(rsi(vm[-200:]))],
        ["Biến động một ngày (60 phiên)", pt(st.pstdev(r[-60:]), 2, False), pt(st.pstdev(rm[-60:]), 2, False)]])]
    ra.append(f"\n- Beta từ đầu 2024: **{so(beta(r, rm), 2)}**, tương quan với VN-Index {so(tuong_quan(r, rm), 2)}.\n- Ngày xấu nhất một năm qua: {pt(min(r1))}. Số phiên giảm sát sàn (từ 6,5%): {sum(x <= -0.065 for x in r1)}/250.\n- VaR 99% một ngày của riêng mã: {pt(-phan_vi(r, 0.01), 1, False)}. Khớp trung bình 20 phiên: {so(gt)} tỷ đồng.")

    dg = []
    for ten, d in (("P/E", v["pe"]), ("P/B", v["pb"])):
        x = [y for _, y in d or []]
        if len(x) > 100:
            dg.append([ten, f"**{so(x[-1], 1)}**", so(phan_vi(x, .25), 1), so(st.median(x), 1), so(phan_vi(x, .75), 1), pt(sum(y < x[-1] for y in x) / len(x), 0, False)])
    ra += ["\n## Định giá so với chính nó 3 năm qua", bang(["", "Hiện tại", "Mức thấp (25%)", "Giữa", "Mức cao (75%)", "Rẻ hơn hiện tại bao nhiêu % số phiên"], dg) if dg else "Không đủ dữ liệu.",
           "Công ty chứng khoán và ngân hàng: nhìn P/B trước." if ck else ""]

    bc = v["bc"] or {}
    q = list(bc)[-8:]
    if q:
        dong = []
        for n in q:
            nt = f"{int(n[:4]) - 1}{n[4:]}"
            a, b = bc[n], bc.get(nt, {})
            t = lambda c: pt(a[c] / b[c] - 1, 0) if a.get(c) and b.get(c) and b[c] > 0 else "–"
            dong.append([f"Q{int(n[5:7]) // 3}/{n[:4]}", so(a.get(21001, 0) / 1e9), t(21001), so(a.get(23000, 0) / 1e9), t(23000), ng(a["ngay_cong_bo"]) if a.get("ngay_cong_bo") else "–"])
        ra += ["\n## Kinh doanh theo quý (tỷ đồng)", bang(["Quý", "Doanh thu", "So cùng kỳ", "Lãi công ty mẹ", "So cùng kỳ", "Ra báo cáo"], dong)]
    cs = v["cs"] or {}
    tien = (cs.get("NET_CASH_TO_EQUITY_AQ") or (None,))[0]
    ghi = [f"Nợ vay trừ tiền mặt: " + ("không có, tiền nhiều hơn nợ" if (tien or 0) >= 0 else f"{so(-tien, 2)} lần vốn chủ") + "."] if tien is not None and not ck else []
    if cs.get("ROAE_TR_AVG5Q"):
        ghi.append(f"ROE 4 quý: {pt(cs['ROAE_TR_AVG5Q'][0], 1, False)}.")
    if cs.get("CFO_TR_GRYOY") and cs.get("CFO_TO_SALES_TR") and cs.get("NET_MARGIN_TR") and not ck:
        ghi.append(f"Tiền thu về từ kinh doanh bằng {pt(cs['CFO_TO_SALES_TR'][0], 1, False)} doanh thu, trong khi biên lãi ròng {pt(cs['NET_MARGIN_TR'][0], 1, False)}: " + ("lãi có tiền thật đi kèm." if cs["CFO_TO_SALES_TR"][0] >= 0.8 * cs["NET_MARGIN_TR"][0] else "**lãi trên sổ chưa về thành tiền, cần tìm lý do.**"))
    ra.append("\n" + "\n".join("- " + x for x in ghi))

    nn, td = [x for _, x in v["nn"] or []], [x for _, x in v["td"] or []]
    if nn:
        chuoi, d = 0, 1 if nn[-1] > 0 else -1
        for x in reversed(nn):
            if x * d <= 0:
                break
            chuoi += 1
        ra += ["\n## Ai đang mua, ai đang bán (tỷ đồng, mua trừ bán)", bang(["", "5 phiên", "20 phiên", "60 phiên"], [
            ["Khối ngoại"] + [so(sum(nn[-n:]) / 1e9, 0, True) for n in (5, 20, 60)],
            ["Tự doanh công ty chứng khoán"] + [so(sum(td[-n:]) / 1e9, 0, True) for n in (5, 20)] + ["–"]]),
            f"\nKhối ngoại đang {'mua' if d > 0 else 'bán'} ròng {chuoi} phiên liền. Tự doanh công bố chậm hơn khối ngoại vài phiên."]
    ra += ["\n## Công ty vừa công bố", "\n".join(f"- {ng(n)}: " + (f"[{t}]({u.replace(' ', '%20')})" if u else t) for n, t, u in v["tin"] or []) or "Không có."]
    ra += ["\n## Tháng 1 năm ngoái công ty đã công bố gì", "\n".join(f"- {ng(n)}: {t}" for n, t in v["tin1"] or []) or "Không có gì trên hệ thống VNDirect. Tìm thêm trên báo: \"ước lãi\", \"hội nghị tổng kết\"."]
    ra.append(f"\n---\nNguồn: VNDirect (giá, định giá, báo cáo tài chính, dòng tiền). Lấy ngày {ng(hom_nay())}/{hom_nay().year}. Máy chỉ đưa số, chưa kết luận mua hay bán.")
    chu = "\n".join(x for x in ra if x != "")
    t = GOC / "ho-so" / "so-lieu" / f"{ma}-{hom_nay()}.md"
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(chu + "\n", encoding="utf-8")
    return chu + f"\n\nĐã lưu: {t.relative_to(GOC).as_posix()}"
