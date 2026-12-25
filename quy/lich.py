"""Lịch việc của nhóm (data/lich.csv) và tự dò xem việc nào đã nộp bằng cách nhìn file trong repo."""
import csv
import datetime as dt
import re
import unicodedata

from .luat import DATA, GOC, LUAT, bang, bay_gio, la_phien, ng

THU = ["thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu", "thứ Bảy", "Chủ nhật"]
CHUA = "CHƯA ĐIỀN"
NHOM = LUAT["nhom"]          # {"pm": "Quân", ...}
TEN = list(NHOM.values())


def _gon(x):
    x = unicodedata.normalize("NFD", str(x or "").lower().replace("đ", "d"))
    return "".join(c for c in x if c.isalnum() and not unicodedata.combining(c))


TAT = {_gon(k): ten for vai, ten in NHOM.items() for k in (vai, ten)}


def ten_cua(x):
    """analyst2, /analyst2, Analyst 2, Huy, huy: đều ra tên người giữ vai đó. Không nhận ra thì trả lại nguyên."""
    return TAT.get(_gon(str(x or "").replace("\\", "/").split("/")[-1]), x)


def doc_lich():
    with open(DATA / "lich.csv", encoding="utf-8") as f:
        return [dict(x, ten=ten_cua(x["ten"])) for x in csv.DictReader(f)]


def _muc(chu, muc):
    """Lấy phần '## A. ...' tới tiêu đề cấp 2 kế tiếp."""
    m = re.search(rf"^## {muc}\..*?(?=^## |\Z)", chu, re.S | re.M)
    return m.group(0) if m else None


def da_nop(nop):
    """True / False / None (không có gì để dò). Mẫu: duong/dan/*.md#A|7 = ít nhất 7 file có mục A đã điền xong."""
    if not nop:
        return None
    mau, _, can = nop.partition("|")
    mau, _, muc = mau.partition("#")
    can = int(can or 1)
    tep = [t for t in sorted(GOC.glob(mau)) if t.is_file() and t.name not in (".gitkeep", "README.md")]
    if mau.endswith(".csv"):
        return bool(tep) and sum(1 for d in tep[0].read_text(encoding="utf-8-sig").splitlines()[1:] if d.strip(", ")) >= can
    dem = 0
    for t in tep:
        if t.suffix == ".md":
            chu = t.read_text(encoding="utf-8")
            chu = _muc(chu, muc) if muc else chu
            dem += chu is not None and CHUA not in chu
        else:
            dem += 1
    return dem >= can


def viec(ten=None, luc=None):
    """Trả về (quá hạn chưa xong, hôm nay, sắp tới, việc hằng ngày)."""
    luc = luc or bay_gio()
    ten = ten_cua(ten)
    cu, nay, toi, ngay = [], [], [], []
    for x in doc_lich():
        if ten and x["ten"] not in (ten, "Tất cả"):
            continue
        if x["ngay"] == "hang-ngay":
            if la_phien(luc.date()) and LUAT["lich"]["bat_dau"] <= luc.date() <= LUAT["lich"]["ket_thuc"]:
                ngay.append(x)
            continue
        han = dt.datetime.fromisoformat(f"{x['ngay']}T{x['gio']}")
        x = dict(x, han=han, xong=da_nop(x["nop"]))
        cach = (han.date() - luc.date()).days
        if cach == 0:
            nay.append(x)
        elif cach < 0 and x["xong"] is False:
            cu.append(x)
        elif 0 < cach <= 3:
            toi.append(x)
    if not toi:
        sau = [x for x in doc_lich() if x["ngay"] != "hang-ngay" and x["ngay"] > str(luc.date() + dt.timedelta(days=3)) and (not ten or x["ten"] in (ten, "Tất cả"))]
        toi = [dict(x, han=dt.datetime.fromisoformat(f"{x['ngay']}T{x['gio']}"), xong=da_nop(x["nop"])) for x in sau[:2]]
    return cu, nay, toi, ngay


def _dong(x, ten):
    dau = {True: "✅", False: "⬜", None: "▫️"}[x.get("xong")]
    h = x["han"]
    return [dau, f"{h:%H:%M} {THU[h.weekday()]} {ng(h.date())}"] + ([] if ten else [x["ten"]]) + [x["viec"], f"`{x['nop'].split('|')[0].split('#')[0]}`" if x["nop"] else "–", f"`{x['lenh']}`"]


def in_lich(ten=None, luc=None):
    luc = luc or bay_gio()
    ten = ten_cua(ten)
    cu, nay, toi, ngay = viec(ten, luc)
    cot = ["", "Hạn"] + ([] if ten else ["Ai"]) + ["Việc", "Nộp ở đâu", "Lệnh"]
    ra = [f"# Việc của {ten or 'cả nhóm'}, {luc:%H:%M} {THU[luc.weekday()]} {ng(luc.date())}/{luc.year}"]
    for tieu, ds in (("Quá hạn, chưa thấy file", cu), ("Hôm nay", nay), ("Sắp tới", toi)):
        if ds:
            ra += [f"\n## {tieu}", bang(cot, [_dong(x, ten) for x in ds])]
    if ngay:
        ra += ["\n## Việc mỗi phiên", bang(["Giờ"] + ([] if ten else ["Ai"]) + ["Việc", "Lệnh"], [[x["gio"]] + ([] if ten else [x["ten"]]) + [x["viec"], f"`{x['lenh']}`"] for x in ngay])]
    if len(ra) == 1:
        ra.append("\nKhông có việc nào trong lịch.")
    ra.append("\n✅ đã thấy file trong repo, ⬜ chưa thấy, ▫️ việc không cần nộp file.")
    return "\n".join(ra)


def bang_viec(giai_doan):
    """Danh sách tích của một giai đoạn, dán thẳng vào GitHub Issue."""
    ds = [x for x in doc_lich() if x["giai_doan"].startswith(str(giai_doan))]
    ra = []
    for v in TEN + ["Tất cả"]:
        cua = [x for x in ds if x["ten"] == v]
        if cua:
            ra.append(f"\n### {v}")
            for x in cua:
                d = dt.date.fromisoformat(x["ngay"])
                ra.append(f"- [ ] **{x['gio']} {THU[d.weekday()]} {ng(d)}**: {x['viec']}" + (f" → `{x['nop'].split('|')[0].split('#')[0]}`" if x["nop"] else "") + f" · gõ `{x['lenh']}`")
    return "\n".join(ra)
