"""Đọc luat.toml, lịch phiên và cách viết số kiểu Việt Nam."""
import datetime as dt
import pathlib
import tomllib

GOC = pathlib.Path(__file__).resolve().parent.parent
DATA = GOC / "data"


def doc_luat():
    with open(GOC / "luat.toml", "rb") as f:
        return tomllib.load(f)


LUAT = doc_luat()


def hom_nay():
    """Ngày hiện tại theo giờ Việt Nam (máy trên web chạy giờ UTC)."""
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).date()


def bay_gio():
    return dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)


def la_phien(d):
    return d.weekday() < 5 and d not in LUAT["lich"]["ngay_nghi"]


def cac_phien(tu, den):
    kq, d = [], tu
    while d <= den:
        if la_phien(d):
            kq.append(d)
        d += dt.timedelta(days=1)
    return kq


def cong_phien(d, n):
    """Ngày của phiên thứ n sau d."""
    while n > 0:
        d += dt.timedelta(days=1)
        if la_phien(d):
            n -= 1
    return d


def so(x, le=0, dau=False):
    """1234567.8 -> 1.234.568 ; le = số chữ số thập phân ; dau = luôn ghi + hoặc −"""
    if x is None:
        return "–"
    s = f"{abs(x):,.{le}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    if float(f"{abs(x):.{le}f}") == 0:
        return s
    return ("−" if x < 0 else "+" if dau else "") + s


def tr(x, le=1, dau=False):
    """Đồng -> triệu đồng."""
    return "–" if x is None else so(x / 1e6, le, dau)


def pt(x, le=1, dau=True):
    """0.123 -> +12,3%"""
    return "–" if x is None else so(x * 100, le, dau) + "%"


def ng(d):
    if isinstance(d, str):
        d = dt.date.fromisoformat(d)
    return f"{d.day}/{d.month}"


def bang(cot, dong):
    """Bảng Markdown."""
    ra = ["| " + " | ".join(cot) + " |", "|" + "---|" * len(cot)]
    ra += ["| " + " | ".join(str(o) for o in d) + " |" for d in dong]
    return "\n".join(ra)
