"""Tạo hồ sơ một mã từ mẫu, và ghi bảng số liệu chung (mục C) vào hồ sơ."""
import re

from . import nguon as ng_
from .danhmuc import thu_lenh
from .luat import DATA, GOC, LUAT, hom_nay, ng
from .ma import bang_ma

N = LUAT["nhom"]
# nhịp: (người viết, người phản biện)
VIET = {i: (N["analyst2"], N["analyst"]) if i == 1 else (N["analyst"], N["analyst2"]) for i in range(4)}


def duong(ma, nhip):
    return GOC / "ho-so" / ("co-dinh" if nhip == 0 else f"nhip-{nhip}") / f"{ma.upper()}.md"


def _ten_cong_ty(ma):
    import csv
    with open(DATA / "nganh.csv", encoding="utf-8") as f:
        return next((x["ten_cong_ty"] for x in csv.DictReader(f) if x["ma"] == ma), "")


def tao(ma, nhip):
    ma, t = ma.upper(), duong(ma, nhip)
    so_lieu = bang_ma(ma)
    if t.exists():
        return t, False, so_lieu
    n = LUAT["nhip"].get(str(nhip))
    a, b = VIET[nhip]
    thay = dict(MA=ma, TEN_NHIP="Danh mục cố định" if nhip == 0 else f"Nhịp {nhip}: {n['ten']}", CONG_TY=_ten_cong_ty(ma), NGANH=ng_.nganh().get(ma, ("", "chưa rõ"))[1], NGUOI_VIET=a, NGUOI_PHAN_BIEN=b,
                MUA=ng(LUAT["lich"]["bat_dau"] if nhip == 0 else n["mua"]), BAN="không được bán tới 28/1" if nhip == 0 else ng(n["ban_muon_nhat"]), NGAY=str(hom_nay()), NGAY_VN=ng(hom_nay()))
    chu = (GOC / "mau" / "ho-so.md").read_text(encoding="utf-8")
    for k, v in thay.items():
        chu = chu.replace("{" + k + "}", v)
    if nhip == 0:
        chu = chu.replace("| CHƯA ĐIỀN | | | |", "| CHƯA ĐIỀN | không cắt được | không bán | 28/1, đề không cho bán |")
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(chu, encoding="utf-8")
    return t, True, so_lieu


def ghi_c(ma, sl, gia, nhip):
    """Chạy thử lệnh rồi thay bảng số trong mục C. Hai dòng nhận xét của hai bạn giữ số liệu được giữ nguyên."""
    t = duong(ma, nhip)
    if not t.exists():
        raise SystemExit(f"Chưa có {t.relative_to(GOC).as_posix()}. Người viết phải tạo hồ sơ trước (/ho-so).")
    bang_, _ = thu_lenh(ma, sl, gia, "co-dinh" if nhip == 0 else "active", nhip)
    chu = t.read_text(encoding="utf-8")
    cu = re.search(r"(?ms)^## C\. .*?(?=^## D\. )", chu).group(0)
    nx = {v: (re.search(rf"(?m)^\*\*{v} nhận xét:\*\* (.+)$", cu) or [None, "CHƯA ĐIỀN"])[1] for v in (N["data1"], N["data2"])}
    moi = "## C. Số liệu chung\n\n" + re.sub(r"(?m)^#+ ", "#### ", bang_) + "".join(f"\n\n**{v} nhận xét:** {c}" for v, c in nx.items()) + "\n\n"
    t.write_text(chu.replace(cu, moi), encoding="utf-8")
    return t
