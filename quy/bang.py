"""Bảng điều khiển của nhóm: BANG-DIEU-KHIEN.md và biểu đồ assets/quy.svg."""
from .danhmuc import doc_gia_tri, doc_lenh, gia_cho, goc_vnindex, kiem_tra, tinh_trang, vi_the
from .lich import THU, _dong, viec
from .luat import GOC, LUAT, bang, bay_gio, cac_phien, ng, pt, so, tr
from .nguon import doc_gia

V, R = LUAT["von"], LUAT["rui_ro"]
MAU = """<style>
.nen{fill:#ffffff}.chu{fill:#191919}.phu{fill:#666666}.luoi{stroke:#e6e6e6}.moc{stroke:#666666}
.a{stroke:#257de0}.b{stroke:#f47230}.fa{fill:#257de0}.fb{fill:#f47230}
text{font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif;font-size:13px}
@media (prefers-color-scheme:dark){.nen{fill:#191919}.chu{fill:#efefef}.phu{fill:#9c9c9c}.luoi{stroke:#333333}.moc{stroke:#9c9c9c}
.a{stroke:#338ced}.b{stroke:#e76624}.fa{fill:#338ced}.fb{fill:#e76624}}
</style>"""


def ve(gt, goc):
    """Hai đường: quỹ và VN-Index, tính % từ 28/12. Hai vạch: mốc dừng và trần lỗ."""
    ngay = cac_phien(LUAT["lich"]["bat_dau"], LUAT["lich"]["ket_thuc"])
    W, H, T, P, D, L = 880, 380, 56, 118, 44, 52
    q = {x["ngay"]: x["tong"] / V["tong"] - 1 for x in gt}
    v = {x["ngay"]: x["vnindex"] / goc - 1 for x in gt} if goc else {}
    tat = list(q.values()) + list(v.values()) + [0.02, -0.11]
    lo, hi = min(tat) - 0.005, max(tat) + 0.005
    X = lambda i: L + (W - L - P) * i / (len(ngay) - 1)
    Y = lambda y: T + (H - T - D) * (hi - y) / (hi - lo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Giá trị quỹ và VN-Index từ 28/12">', MAU, f'<rect class="nen" width="{W}" height="{H}" rx="8"/>']
    s.append(f'<text class="chu" x="{L}" y="26" style="font-size:15px;font-weight:600">Quỹ và VN-Index, thay đổi từ 28/12</text>')
    s.append(f'<circle class="fa" cx="{W - 250}" cy="21" r="5"/><text class="chu" x="{W - 240}" y="26">Quỹ của nhóm</text><circle class="fb" cx="{W - 130}" cy="21" r="5"/><text class="chu" x="{W - 120}" y="26">VN-Index</text>')
    k = -0.20
    while k <= hi:
        if k >= lo:
            s.append(f'<line class="luoi" x1="{L}" x2="{W - P}" y1="{Y(k):.1f}" y2="{Y(k):.1f}" stroke-width="{1.5 if abs(k) < 1e-9 else 1}"/><text class="phu" x="{L - 8}" y="{Y(k) + 4:.1f}" text-anchor="end">{pt(k, 0)}</text>')
        k = round(k + 0.02, 2)
    for y, ten in ((-R["cau_dao"] / V["tong"], f"Cầu dao −{tr(R['cau_dao'], 0)}tr"), (-R["lo_toi_da"] / V["tong"], f"Trần lỗ −{tr(R['lo_toi_da'], 0)}tr")):
        s.append(f'<line class="moc" x1="{L}" x2="{W - P}" y1="{Y(y):.1f}" y2="{Y(y):.1f}" stroke-width="1.5" stroke-dasharray="6 4"/><text class="phu" x="{W - P + 6}" y="{Y(y) + 4:.1f}">{ten}</text>')
    moc = {LUAT["lich"]["bat_dau"]: "Cố định", **{n["mua"]: f"Nhịp {i}" for i, n in LUAT["nhip"].items()}, LUAT["lich"]["ket_thuc"]: "Bán hết"}
    for i, d in enumerate(ngay):
        if d in moc:
            s.append(f'<line class="luoi" x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{T}" y2="{H - D}"/><text class="phu" x="{X(i):.1f}" y="{H - 24}" text-anchor="middle">{ng(d)}</text><text class="phu" x="{X(i):.1f}" y="{H - 8}" text-anchor="middle">{moc[d]}</text>')
    cuoi = []
    for lop, dl in (("b", v), ("a", q)):
        diem = [(X(i), Y(dl[str(d)]), dl[str(d)]) for i, d in enumerate(ngay) if str(d) in dl]
        if not diem:
            continue
        s.append(f'<polyline class="{lop}" fill="none" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y, _ in diem)}"/>')
        x, y, gtr = diem[-1]
        s.append(f'<circle class="f{lop}" cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
        cuoi.append((y, x, gtr))
    if len(cuoi) == 2 and abs(cuoi[0][0] - cuoi[1][0]) >= 15:
        s += [f'<text class="chu" x="{x + 8:.1f}" y="{y + 4:.1f}">{pt(g)}</text>' for y, x, g in cuoi]
    elif cuoi:
        s.append(f'<text class="chu" x="{cuoi[-1][1] + 8:.1f}" y="{cuoi[-1][0] + 4:.1f}">Quỹ {pt(cuoi[-1][2])}</text>')
    if not q:
        s.append(f'<text class="phu" x="{(L + W - P) / 2}" y="{Y(-0.03):.1f}" text-anchor="middle">Đường đầu tiên xuất hiện sau khi chốt ngày 28/12</text>')
    return "\n".join(s + ["</svg>"])


def tao():
    luc, lenh, gt = bay_gio(), doc_lenh(), doc_gia_tri()
    vni = {x["ngay"]: x["dong_cua"] for x in doc_gia("VNINDEX")}
    goc = goc_vnindex(vni)
    (GOC / "assets").mkdir(exist_ok=True)
    (GOC / "assets" / "quy.svg").write_text(ve(gt, goc), encoding="utf-8")
    gia, nguon = gia_cho({k[2] for k, v in vi_the(lenh).items() if v["sl"] > 0})
    t = tinh_trang(lenh, gia)
    moi = gt[-1] if gt else None
    hon = f"{pt(moi['tong'] / V['tong'] - moi['vnindex'] / goc)}" if moi and goc else "–"
    ra = ["# Bảng điều khiển", f"\nCập nhật {luc:%H:%M} {THU[luc.weekday()]} {ng(luc.date())}/{luc.year}. File này do máy viết, đừng sửa tay: `python -m quy bang`.\n",
          bang(["Quỹ", "Lãi lỗ", "So với VN-Index", "Tiền mặt", "Đã dùng ngân sách lỗ", "Còn tới mốc dừng"], [[f"**{tr(t['tong'])} triệu**", f"{tr(t['lai'], 1, True)} triệu ({pt(t['lai'] / V['tong'])})", hon, f"{tr(t['tien'])} triệu", pt(max(0, -t["lai"]) / R["lo_toi_da"], 0, False), f"{tr(R['cau_dao'] + min(0, t['lai']))} triệu"]]),
          "\n![Quỹ và VN-Index](assets/quy.svg)\n"]
    loi = kiem_tra(lenh)
    if loi:
        ra += ["## ❌ Sổ lệnh đang có chỗ sai luật", *["- " + x for x in loi], ""]
    ra.append("## Đang giữ gì")
    if t["mo"]:
        ra.append(bang(["Mã", "Phần", "Số lượng", "Giá mua", "Giá nay", "Lãi lỗ", "Điểm cắt", "Bán muộn nhất"], [[f"**{m}**", "cố định" if p == "co-dinh" else f"nhịp {n}", so(x["sl"]), so(x["gia_mua"]), so(gia[m]), pt(gia[m] / x["gia_mua"] - 1), "–" if p == "co-dinh" else so(x["cat"]), "–" if p == "co-dinh" else ng(LUAT["nhip"][str(n)]["ban_muon_nhat"])] for (p, n, m), x in sorted(t["mo"].items(), key=lambda k: (k[0][0], k[0][1], k[0][2]))]) + f"\n\nGiá lấy từ {nguon}.")
    else:
        ra.append("Chưa có mã nào. Danh mục cố định mua ngày 28/12.")
    ra.append("\n## Tiền đi theo nhịp nào")
    dong = [["Cố định", ng(LUAT["lich"]["bat_dau"]), "giữ tới 28/1", tr(V["co_dinh"], 0), tr(sum(x["von"] + 0 for k, x in t["vt"].items() if k[0] == "co-dinh")), ", ".join(sorted(k[2] for k in t["vt"] if k[0] == "co-dinh")) or "–"]]
    for i, n in LUAT["nhip"].items():
        cua = {k[2]: x for k, x in t["vt"].items() if k[0] == "active" and k[1] == int(i)}
        dong.append([f"Nhịp {i}: {n['ten']}", ng(n["mua"]), ng(n["ban_muon_nhat"]), tr(V["moi_nhip"], 0), tr(sum(x["tien_mua"] for x in cua.values())), ", ".join(f"{m}{'' if x['sl'] else ' (đã bán, ' + tr(x['chot'], 1, True) + 'tr)'}" for m, x in sorted(cua.items())) or "–"])
    ra.append(bang(["", "Mua", "Bán muộn nhất", "Được dùng (triệu)", "Đã mua (triệu)", "Mã"], dong))
    cu, nay, toi, ngay = viec(None, luc)
    for tieu, ds in (("⏰ Quá hạn, chưa thấy file", cu), ("Việc hôm nay", nay), ("Sắp tới", toi[:10])):
        if ds:
            ra += [f"\n## {tieu}", bang(["", "Hạn", "Ai", "Việc", "Nộp ở đâu", "Lệnh"], [_dong(x, None) for x in ds])]
    if ngay:
        ra.append("\nViệc mỗi phiên: " + "; ".join(f"{x['gio']} {x['ten']} `{x['lenh']}`" for x in ngay) + ".")
    (GOC / "BANG-DIEU-KHIEN.md").write_text("\n".join(ra) + "\n", encoding="utf-8")
    return f"Đã cập nhật BANG-DIEU-KHIEN.md và assets/quy.svg. Quỹ {tr(t['tong'])} triệu, {len(cu)} việc quá hạn."
