"""Thử chiến lược của nhóm trên quá khứ HOSE, đúng luật trong luat.toml.

  python -m quy backtest nguoc-dong                  thử trên đoạn HỌC (2018 tới hết 2023)
  python -m quy backtest nguoc-dong giam=-0.25       đổi một ngưỡng rồi thử lại
  python -m quy backtest nguoc-dong --luoi           đổi từng ngưỡng một, xem kết quả có vững không
  python -m quy backtest nguoc-dong --thi            mở đoạn THI (2024 tới nay). Chỉ mở khi đã chốt ngưỡng

Tín hiệu lấy ở giá đóng cửa hôm nay, mua giá mở cửa phiên sau, phiên thứ hai sau đó mới được bán,
ngày nằm sàn thì không bán được, trừ phí hai chiều.
"""
import bisect
import csv
import datetime as dt
import gzip
import json
import statistics as st

from . import nguon as ng_
from .luat import DATA, GOC, LUAT, bang, hom_nay, pt

L, P = LUAT["loc"], LUAT["phi"]
KHO = ng_.CACHE / "hose.json.gz"
NHAT_KY = GOC / "ket-qua" / "backtest-nhat-ky.csv"
THI_TU = "2024-01-01"
TET = ["2018-02-16", "2019-02-05", "2020-01-25", "2021-02-12", "2022-02-01", "2023-01-22", "2024-02-10", "2025-01-29", "2026-02-17"]
TEN = {"giam": "mã giảm trong 60 phiên", "yeu": "VN-Index dưới đỉnh một năm", "hang": "lấy bao nhiêu mã thanh khoản lớn nhất",
       "hon": "hơn VN-Index 20 phiên", "cat": "cắt lỗ", "giu": "giữ tối đa (phiên)", "chot": "chốt lãi (0 là không đặt)"}
GOC_TS = {"nguoc-dong": dict(giam=L["giam_60_phien"], yeu=L["thi_truong_yeu"], hang=L["hang_toi_da"], cat=LUAT["rui_ro"]["cat_lo"], giu=15, chot=0.0),
          "tet": dict(hon=0.0, cat=LUAT["rui_ro"]["cat_lo"], giu=10, chot=0.0)}
LUOI = {"giam": [-0.10, -0.15, -0.20, -0.25, -0.30], "yeu": [0.0, -0.10, -0.15, -0.20], "hang": [15, 30, 50, 100],
        "hon": [-0.05, 0.0, 0.03, 0.06], "cat": [0.05, 0.07, 0.10, 0.15], "giu": [5, 10, 15, 20], "chot": [0.0, 0.07, 0.10, 0.14]}


# ---------------------------------------------------------------- dữ liệu
def _tai():
    """Tải cả sàn một lượt: giá điều chỉnh đổi sau mỗi lần chia cổ tức, nên không ghép bản cũ với bản mới."""
    quy = [(f"{n}-{a}", f"{n}-{b}") for n in range(2017, hom_nay().year + 1)
           for a, b in (("01-01", "03-31"), ("04-01", "06-30"), ("07-01", "09-30"), ("10-01", "12-31")) if f"{n}-{a}" <= str(hom_nay())]
    lay = lambda q: ng_.vnd("stock_prices", f"floor:HOSE~type:STOCK~date:gte:{q[0]}~date:lte:{q[1]}", 60000, None,
                            "code,date,adOpen,adClose,nmValue", 0)
    kq = ng_.nhieu(lay, quy, 6)
    thieu = [q[0] for q in quy if not kq.get(q)]
    if thieu:
        raise SystemExit(f"Chưa tải đủ giá, thiếu quý bắt đầu {', '.join(thieu)}. Chạy lại sau vài phút.")
    chi_so = {}
    for tu in ("2017-01-01", "2022-01-01"):  # mỗi lần tải tối đa 2.000 phiên
        chi_so.update((x["ngay"], x["dieu_chinh"]) for x in ng_.gia_lich_su("VNINDEX", tu))
    vni = sorted(chi_so.items())
    if (hom_nay() - dt.date.fromisoformat(vni[-1][0])).days > 12 or any(
            (dt.date.fromisoformat(b[0]) - dt.date.fromisoformat(a[0])).days > 12 for a, b in zip(vni, vni[1:])):
        raise SystemExit("Chuỗi VN-Index bị hổng. Chạy lại sau vài phút.")
    vt = {n: i for i, (n, _) in enumerate(vni)}
    ma = {}
    for ds in kq.values():
        for x in ds:
            i = vt.get(x["date"])
            if i is not None and x.get("adClose"):
                o = ma.setdefault(x["code"], {})
                o[i] = [round((x.get("adOpen") or x["adClose"]) * 1000), round(x["adClose"] * 1000), round((x.get("nmValue") or 0) / 1e9, 2)]
    return dict(lay=str(hom_nay()), ngay=[n for n, _ in vni], vni=[v for _, v in vni], ma={m: sorted(o.items()) for m, o in ma.items()})


def du_lieu():
    d = None
    if KHO.exists():
        with gzip.open(KHO, "rt", encoding="utf-8") as f:
            d = json.load(f)
    if not d or (hom_nay() - dt.date.fromisoformat(d["lay"])).days >= 7:
        print("Đang tải giá cả sàn HOSE từ 2017, khoảng một hai phút, mỗi tuần một lần…")
        d = _tai()
        KHO.parent.mkdir(exist_ok=True)
        with gzip.open(KHO, "wt", encoding="utf-8") as f:
            json.dump(d, f)
    n = len(d["ngay"])
    for m, o in d["ma"].items():
        a = [None] * n
        for i, x in o:
            a[i] = x
        d["ma"][m] = a
    return d


# ---------------------------------------------------------------- mô phỏng
def mot_lenh(a, i, ts):
    """Mua ở phiên i, trả về (phiên bán, lợi suất sau phí). a: [giá mở, giá đóng, tỷ đồng] từng phiên."""
    if a[i] is None or not a[i - 1] or a[i][0] >= a[i - 1][1] * 1.068:  # mở cửa trần: coi như không mua được
        return None
    mua, cuoi = a[i][0], min(i + int(ts["giu"]), len(a) - 1)
    ban = lambda k: (k, a[k][1] / mua * (1 - P["ban"]) / (1 + P["mua"]) - 1)
    muon = ds = None
    for k in range(i + P["cho_ban_phien"], len(a)):
        if a[k] is None:
            continue
        ds = k
        lai = a[k][1] / mua - 1
        muon = muon or k >= cuoi or lai <= -ts["cat"] or (ts["chot"] > 0 and lai >= ts["chot"])
        san = a[k - 1] and a[k][1] <= a[k - 1][1] * 0.932
        if muon and not san:
            return ban(k)
    return ban(ds) if ds and ds >= cuoi else None  # chưa tới hạn bán thì bỏ, không tính


def _hang(d, i):
    """Mã đủ thanh khoản tại phiên i, từ lớn tới nhỏ, đã bỏ ngành cấm."""
    kq = []
    for m, a in d["ma"].items():
        v = [x[2] for x in a[i - 19:i + 1] if x]
        if len(v) == 20 and a[i - 60] and st.fmean(v) >= L["thanh_khoan"]:
            kq.append((-st.fmean(v), m))
    return [m for _, m in sorted(kq)]


def ngay_xet(d, loai):
    n = d["ngay"]
    if loai == "nguoc-dong":
        return [i for i in range(250, len(n) - 1) if n[i] >= "2018"]  # mọi phiên, để kết quả không phụ thuộc may rủi chọn ngày
    kq = []
    truoc = (dt.date(2027, 2, 6) - LUAT["nhip"]["1"]["mua"]).days  # năm nay mua trước Tết chừng này ngày
    for t in TET:
        g = str(dt.date.fromisoformat(t) - dt.timedelta(days=truoc))
        i = bisect.bisect_left(n, g)
        kq += [k for k in range(i - 3, i + 2) if k >= 60]  # thêm vài phiên quanh đó cho đỡ may rủi
    return kq


def nen(d, loai):
    """Phần không phụ thuộc ngưỡng, tính một lần dùng cho mọi lần thử."""
    nganh = ng_.nganh()
    tet = set()
    if loai == "tet":
        with open(DATA / "nhom-tet.csv", encoding="utf-8") as f:
            tet = {x["ma"] for x in csv.DictReader(f)}
    kq, v = [], d["vni"]
    for i in ngay_xet(d, loai):
        h = _hang(d, i)
        ds = [(m, r, d["ma"][m][i][1] / d["ma"][m][i - 60][1] - 1, d["ma"][m][i][1] / d["ma"][m][i - 20][1] - 1 if d["ma"][m][i - 20] else None)
              for r, m in enumerate(h, 1) if nganh.get(m, ("",))[0] not in L["nganh_cam"]]
        kq.append(dict(i=i, ds=ds, duoi=v[i] / max(v[max(0, i - 249):i + 1]) - 1, vni20=v[i] / v[i - 20] - 1, tet=tet))
    return kq


def chay(d, nn, loai, ts, tu, den):
    """Trả về danh sách lệnh và danh sách lệnh bốc thăm cùng ngày, trong khoảng [tu, den)."""
    lenh, tham, nho = [], [], {}
    for x in nn:
        i = x["i"]
        if not tu <= d["ngay"][i] < den:
            continue
        if loai == "nguoc-dong":
            if x["duoi"] > ts["yeu"]:
                continue
            chon = {m for m, r, p60, _ in x["ds"] if r <= ts["hang"] and p60 <= ts["giam"]}
        else:
            chon = {m for m, _, _, p20 in x["ds"] if m in x["tet"] and p20 is not None and p20 - x["vni20"] > ts["hon"]}
        if not chon:
            continue
        for m, *_ in x["ds"]:
            r = mot_lenh(d["ma"][m], i + 1, ts)
            if not r:
                continue
            y = dict(ma=m, ngay=d["ngay"][i + 1], i=i + 1, lai=r[1], hon=r[1] - (d["vni"][r[0]] / d["vni"][i] - 1))
            tham.append(y)
            if m in chon:
                lenh.append(y)
    return lenh, tham


def dot(lenh):
    """Số đợt: các lệnh cách nhau quá 20 phiên mới tính là đợt khác. Lệnh cùng đợt thắng thua cùng nhau."""
    i, n = sorted({x["i"] for x in lenh}), 0
    for k, v in enumerate(i):
        n += k == 0 or v - i[k - 1] > 20
    return n


def tom(lenh, tham):
    if not lenh:
        return None
    # mỗi ngày mua tính một phiếu, để ngày có nhiều mã không lấn át
    def theo_ngay(ds, k):
        g = {}
        for x in ds:
            g.setdefault(x["ngay"], []).append(x[k])
        return st.fmean(st.fmean(v) for v in g.values())
    s = sorted(x["lai"] for x in lenh)
    return dict(n=len(s), dot=dot(lenh), thang=sum(x > 0 for x in s) / len(s), lai=theo_ngay(lenh, "lai"), hon=theo_ngay(lenh, "hon"),
                chon=theo_ngay(lenh, "lai") - theo_ngay(tham, "lai"), xau5=st.fmean(s[:max(1, len(s) // 20)]), xau=s[0])


def ket_luan(hoc, thi=None):
    if not hoc or hoc["dot"] < 5:
        return "ÍT DỮ LIỆU: dưới 5 đợt. Ngưỡng quá chặt, nới ra rồi thử lại."
    if hoc["chon"] <= 0 or hoc["lai"] <= 0:
        return "UNDERFITTING (chưa bắt được gì): " + ("chọn mã không hơn bốc thăm cùng ngày." if hoc["chon"] <= 0 else "có hơn bốc thăm nhưng trừ phí thì lỗ.") + " Cần một ý mới, không phải chỉnh thêm số."
    if not thi:
        return "Đoạn HỌC có lợi thế. Chạy --luoi xem có vững không, chốt ngưỡng rồi mới chạy --thi."
    if thi["chon"] <= 0 or thi["lai"] <= 0:
        return "OVERFITTING (học vẹt): đẹp ở đoạn HỌC, mất ở đoạn THI. Bỏ ngưỡng này, quay về bản đơn giản hơn."
    if thi["dot"] < 5 or thi["chon"] < hoc["chon"] / 2:
        return "YẾU: đoạn THI vẫn dương nhưng ít đợt hoặc lợi thế teo quá nửa. Chỉ dùng để tham khảo."
    return "TẠM DÙNG ĐƯỢC: hai đoạn cùng có lợi thế. Vẫn cần hồ sơ từng mã."


COT = ["Đoạn", "Số lệnh", "Số đợt", "Tỷ lệ lãi", "Lãi trung bình sau phí", "Hơn VN-Index", "Hơn bốc thăm cùng ngày", "5% tệ nhất"]


def dong(ten, x):
    return [ten] + (["0"] + ["–"] * 6 if not x else [str(x["n"]), str(x["dot"]), pt(x["thang"], 0, False), pt(x["lai"]), pt(x["hon"]), pt(x["chon"]), pt(x["xau5"])])


def _ghi(loai, ts, cach, x, kl):
    """Nhật ký mọi lần thử. Thử càng nhiều thì càng dễ gặp may, nên phải đếm."""
    moi = not NHAT_KY.exists()
    NHAT_KY.parent.mkdir(exist_ok=True)
    with open(NHAT_KY, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if moi:
            w.writerow(["ngay", "chien_luoc", "nguong", "doan", "so_lenh", "so_dot", "lai_tb", "hon_boc_tham", "ket_luan"])
        w.writerow([str(hom_nay()), loai, " ".join(f"{k}={v:g}" for k, v in ts.items()), cach]
                   + ([x["n"], x["dot"], f"{x['lai']:.4f}", f"{x['chon']:.4f}"] if x else [0, 0, "", ""]) + [kl.split(":")[0]])
    with open(NHAT_KY, encoding="utf-8") as f:
        ds = [r for r in csv.DictReader(f) if r["chien_luoc"] == loai]
    return len({r["nguong"] for r in ds}), sum(r["doan"] == "thi" for r in ds)


def doc_ts(loai, ds):
    ts = dict(GOC_TS[loai])
    for x in ds:
        k, _, v = x.partition("=")
        if k not in ts or not v:
            raise SystemExit(f"Không hiểu '{x}'. Đổi được: " + ", ".join(f"{k}={g:g} ({TEN[k]})" for k, g in ts.items()))
        ts[k] = float(v)
    return ts


def lam(loai, ds=(), luoi=False, thi=False, ghi=True):
    if loai not in GOC_TS:
        raise SystemExit("Chọn nguoc-dong (nhịp 2, 3) hoặc tet (nhịp 1).")
    ts = doc_ts(loai, ds)
    d = du_lieu()
    nn = nen(d, loai)
    hoc = tom(*chay(d, nn, loai, ts, "2018", THI_TU))
    chu = [f"# Backtest {loai}, giá tới {d['ngay'][-1]}", "",
           "Ngưỡng: " + "; ".join(f"{TEN[k]} **{v:g}**" for k, v in ts.items()) + ".", ""]
    if luoi:
        r = []
        for k in ts:
            for v in sorted(set(LUOI[k]) | {ts[k]}):
                x = tom(*chay(d, nn, loai, {**ts, k: v}, "2018", THI_TU))
                r.append([TEN[k], f"**{v:g}** (đang dùng)" if v == ts[k] else f"{v:g}"] + dong("", x)[1:])
        chu += ["Đổi từng ngưỡng một, chỉ trên đoạn HỌC 2018–2023:", "", bang(["Ngưỡng", "Giá trị"] + COT[1:], r), "",
                "Cách đọc: số bên cạnh cũng tốt gần bằng thì ngưỡng vững. Chỉ một giá trị đẹp, hai bên đều xấu thì là may mắn, đừng chọn."]
        kl = ket_luan(hoc)
        x, cach = hoc, "luoi"
    else:
        t = tom(*chay(d, nn, loai, ts, THI_TU, "2100")) if thi else None
        r = [dong("HỌC 2018–2023", hoc)] + ([dong("THI 2024 tới nay", t)] if thi else [])
        for n in range(2018, hom_nay().year + 1 if thi else 2024):
            x = tom(*chay(d, nn, loai, ts, f"{n}", f"{n + 1}"))
            if x:
                r.append(dong(f"  {n}", x))
        kl = ket_luan(hoc, t)
        if thi and not t:
            kl = "ÍT DỮ LIỆU: đoạn THI không có lệnh nào."
        chu += [bang(COT, r)]
        x, cach = (t, "thi") if thi else (hoc, "hoc")
    so_bo, so_thi = _ghi(loai, ts, cach, x, kl) if ghi else (0, 0)
    chu += ["", f"**Kết luận: {kl}**", ""]
    if so_bo:
        chu += [f"Đã thử {so_bo} bộ ngưỡng, mở đoạn THI {so_thi} lần." + (" Thử nhiều thì thế nào cũng có một bộ đẹp do may; đừng chọn bộ đẹp nhất, chọn bộ giải thích được." if so_bo > 10 else "")
                + (" Đoạn THI mở quá 3 lần thì không còn là đề thi nữa." if so_thi > 3 else ""), ""]
    chu += ["Giới hạn: chỉ gồm mã còn niêm yết hôm nay nên đẹp hơn thực tế; chưa biết lý do từng mã bị bán; quá khứ không bảo đảm tương lai. Nguồn: VNDirect."]
    return "\n".join(chu), dict(hoc=hoc, thi=None if luoi else (t if thi else None), kl=kl)
