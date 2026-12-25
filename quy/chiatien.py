"""Chia tiền cho các mã ĐÃ được chọn. Công cụ này không chọn mã.

  python -m quy chia-tien MÃ MÃ MÃ MÃ MÃ --co-dinh    200 triệu, mỗi mã 25–50 triệu
  python -m quy chia-tien MÃ MÃ                       active, luật là mỗi mã 50 triệu

So ba cách chia trên quá khứ theo kiểu cuốn chiếu: chỉ dùng 250 phiên trước để chia, rồi đo 21 phiên sau.
"""
import statistics as st

from . import nguon as ng_
from .luat import LUAT, bang, pt, so, tr
from .tinh import loi_suat, phan_vi, tuong_quan

V, P = LUAT["von"], LUAT["phi"]
HOC, GIU = 250, 21


def kep(w, thap, cao):
    """Đưa tỷ trọng về trong khoảng [thap, cao] mà tổng vẫn bằng 1."""
    w = {m: max(x, 1e-9) for m, x in w.items()}
    a, b = 0.0, 1e6
    for _ in range(100):
        k = (a + b) / 2
        if sum(min(cao, max(thap, x * k)) for x in w.values()) < 1:
            a = k
        else:
            b = k
    return {m: min(cao, max(thap, x * b)) for m, x in w.items()}


def chia_deu(r, thap, cao):
    return {m: 1 / len(r) for m in r}


def theo_rung(r, thap, cao):
    """Mã rung mạnh cầm ít hơn: tỷ trọng tỷ lệ nghịch với độ lệch chuẩn."""
    n = {m: 1 / st.pstdev(v) for m, v in r.items()}
    t = sum(n.values())
    return kep({m: x / t for m, x in n.items()}, thap, cao)


def it_rung(r, thap, cao):
    """Cả rổ rung ít nhất. Tương quan kéo một nửa về mức trung bình để đỡ học vẹt một năm cụ thể."""
    ma = list(r)
    s = {m: st.pstdev(r[m]) for m in ma}
    tq = {(a, b): tuong_quan(r[a], r[b]) for a in ma for b in ma if a < b}
    tb = st.fmean(tq.values()) if tq else 0
    c = lambda a, b: s[a] * s[b] * (1 if a == b else 0.5 * tq[min(a, b), max(a, b)] + 0.5 * tb)
    q = {(a, b): c(a, b) for a in ma for b in ma}
    w = theo_rung(r, thap, cao)
    buoc = 0.2 / max(q[m, m] for m in ma)
    for _ in range(300):
        w = _chieu({a: w[a] - buoc * sum(q[a, b] * w[b] for b in ma) for a in ma}, thap, cao)
    return w


def _chieu(w, thap, cao):
    """Điểm gần w nhất mà mỗi mã nằm trong [thap, cao] và tổng bằng 1."""
    a, b = -2.0, 2.0
    for _ in range(60):
        k = (a + b) / 2
        if sum(min(cao, max(thap, x + k)) for x in w.values()) < 1:
            a = k
        else:
            b = k
    return {m: min(cao, max(thap, x + b)) for m, x in w.items()}


CACH = {"Chia đều": chia_deu, "Mã rung mạnh cầm ít": theo_rung, "Cả rổ rung ít nhất": it_rung}


def thu(r, thap, cao):
    """Cuốn chiếu: {cách: [lợi suất ngày của rổ, toàn bộ nằm ngoài đoạn dùng để chia]}"""
    n = len(next(iter(r.values())))
    kq = {c: [] for c in CACH}
    for i in range(HOC, n, GIU):
        truoc = {m: v[i - HOC:i] for m, v in r.items()}
        for c, f in CACH.items():
            w = f(truoc, thap, cao)
            kq[c] += [sum(w[m] * r[m][k] for m in r) for k in range(i, min(i + GIU, n))]
    return kq


def _do(x):
    g = [1.0]
    for v in x:
        g.append(g[-1] * (1 + v))
    return dict(rung=st.pstdev(x), var=-phan_vi(x, LUAT["rui_ro"]["var_xac_suat"]), thang=min(g[i] / g[i - GIU] - 1 for i in range(GIU, len(g))))


def lam(ma, co_dinh=False):
    ma = list(dict.fromkeys(m.upper() for m in ma))
    if len(ma) < 2:
        raise SystemExit("Cần ít nhất 2 mã.")
    if co_dinh and len(ma) < V["co_dinh_so_ma"]:
        raise SystemExit("Danh mục cố định cần ít nhất 5 mã.")
    tong = V["co_dinh"] if co_dinh else V["moi_ma_active"] * len(ma)
    thap, cao = ((V["co_dinh_ma_it_nhat"], V["co_dinh_ma_nhieu_nhat"]) if co_dinh else (0.7 * V["moi_ma_active"], 1.3 * V["moi_ma_active"]))
    thap, cao = thap / tong, cao / tong
    if not thap * len(ma) <= 1 <= cao * len(ma):
        raise SystemExit(f"{len(ma)} mã không chia vừa {tr(tong)} triệu khi mỗi mã phải từ {tr(thap * tong)} tới {tr(cao * tong)} triệu.")
    for m in ma:
        if not (ng_.DATA / "gia" / f"{m}.csv").exists():
            ng_.luu_gia(m)
    ngay, g = ng_.khop_ngay(ma, LUAT["loc"]["gia_tu"])
    r = {m: loi_suat(g[m]) for m in ma}
    if len(ngay) < HOC + 3 * GIU:
        raise SystemExit("Có mã chưa đủ lịch sử giá để thử.")
    do = {c: _do(x) for c, x in thu(r, thap, cao).items()}
    gan = {m: v[-HOC:] for m, v in r.items()}
    w = {c: f(gan, thap, cao) for c, f in CACH.items()}
    nhat = min(do, key=lambda c: do[c]["rung"])
    if do[nhat]["rung"] > 0.95 * do["Chia đều"]["rung"]:
        nhat = "Chia đều"
    gia = {m: ng_.doc_gia(m)[-1]["dong_cua"] for m in ma}
    cp = lambda m, t: int(t / (1 + P["mua"]) / gia[m] // P["lo"] * P["lo"])
    dung = w[nhat] if co_dinh else chia_deu(gan, 0, 1)
    chu = [f"# Chia tiền cho {', '.join(ma)}: {tr(tong)} triệu, giá đóng cửa {ngay[-1]}", "",
           bang(["Cách chia"] + ma + ["Rung mỗi ngày", "VaR 99% một ngày", "Tháng tệ nhất"],
                [[f"**{c}**" if c == nhat else c] + [f"{tr(w[c][m] * tong)} tr" for m in ma] + [pt(do[c]["rung"], 2, False), pt(do[c]["var"], 1, False), pt(do[c]["thang"])] for c in CACH]), "",
           f"Ba cột cuối đo trên {len(ngay) - 1 - HOC} phiên mà cách chia chưa từng nhìn thấy.", ""]
    if co_dinh:
        chu += [f"**Kết luận: {nhat.lower()}.** " + ("Hai cách còn lại không giảm rung được quá 5%, chưa đáng để phức tạp hơn." if nhat == "Chia đều" else f"Giảm rung {pt(1 - do[nhat]['rung'] / do['Chia đều']['rung'], 0, False)} so với chia đều.")]
    else:
        chu += [f"**Kết luận: mỗi mã {tr(V['moi_ma_active'])} triệu, đúng luật.** Dòng khác chỉ để xem mã nào đang rung hơn; muốn chia lệch thì mang ra họp để Quân sửa luật."]
    chu += ["", bang(["Mã", "Số cổ phiếu", "Tiền, gồm phí", "Rung mỗi ngày", "Nếu cắt thì mất khoảng"],
                     [[f"**{m}**", so(cp(m, dung[m] * tong)), f"{tr(cp(m, dung[m] * tong) * gia[m] * (1 + P['mua']))} tr", pt(st.pstdev(gan[m]), 1, False),
                       "không cắt" if co_dinh else f"{tr(dung[m] * tong * LUAT['rui_ro']['lo_du_phong_moi_ma'] / V['moi_ma_active'])} tr"] for m in ma])]
    cap = sorted(((tuong_quan(gan[a], gan[b]), a, b) for a in ma for b in ma if a < b), reverse=True)
    chu += ["", f"Hai mã đi cùng nhau nhất: {cap[0][1]} và {cap[0][2]}, tương quan {so(cap[0][0], 2)}."
            + (" Trên 0,70: thật ra gần như một mã, nên đổi một trong hai." if cap[0][0] >= LUAT["rui_ro"]["tuong_quan_canh_bao"] else "")]
    chu += ["", "Công cụ không dự đoán lãi. Dự đoán lãi rồi tối ưu theo đó là kiểu học vẹt hay gặp nhất khi chia tiền. Nguồn giá: VNDirect."]
    return "\n".join(chu), dict(w=w, do=do, nhat=nhat, cp={m: cp(m, dung[m] * tong) for m in ma})
