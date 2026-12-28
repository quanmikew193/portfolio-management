"""Lấy dữ liệu công khai từ VNDirect, SSI và DNSE. Không cần tài khoản, không cần cài thêm gì.

SSI chỉ mở cho máy ở Việt Nam, nên giá trong phiên lấy từ cả ba nguồn rồi chọn bản mới nhất.
Mất mạng hoặc bị chặn thì các hàm giá đọc bản đã lưu trong data/gia.
"""
import concurrent.futures as cf
import csv
import datetime as dt
import gzip
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from .luat import DATA, GOC, LUAT, hom_nay

VND = "https://api-finfo.vndirect.com.vn/v4/"
SSI = "https://iboard-query.ssi.com.vn/stock/"
DNSE = "https://services.entrade.com.vn/chart-api/v2/ohlcs/stock"
VN = dt.timezone(dt.timedelta(hours=7))
CACHE = GOC / ".cache"

HUONG_DAN_MANG = """Không lấy được dữ liệu từ mạng.
- Đang dùng Claude trên web: vào phần môi trường (Environment) > Network access > Limited,
  thêm hai dòng này vào Allowed domains rồi mở phiên mới:
      api-finfo.vndirect.com.vn
      services.entrade.com.vn
- Đang dùng trên máy: kiểm tra mạng rồi chạy lại sau một phút."""


class KhongCoMang(Exception):
    pass


def tai(url, giu=600, lan=3, cho=30):
    """Tải JSON, giữ bản tạm trong .cache để khỏi gọi lại nhiều lần. giu = số giây dùng lại."""
    CACHE.mkdir(exist_ok=True)
    tep = CACHE / (hashlib.md5(url.encode()).hexdigest() + ".json")
    if giu and tep.exists() and time.time() - tep.stat().st_mtime < giu:
        return json.loads(tep.read_text(encoding="utf-8"))
    loi = None
    for i in range(lan):
        try:
            # Chỉ gửi User-Agent: thêm Accept thì VNDirect trả lỗi 406
            y = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(y, timeout=cho) as r:
                b = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    b = gzip.decompress(b)
            j = json.loads(b.decode("utf-8"))
            tep.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8")
            return j
        except urllib.error.HTTPError as e:
            loi = e
            if e.code == 403:
                break
        except Exception as e:  # mạng chập chờn: thử lại
            loi = e
        time.sleep(0.7 * (i + 1))
    raise KhongCoMang(f"{HUONG_DAN_MANG}\nLỗi kỹ thuật: {loi}")


def vnd(bang, q, size=1000, sort=None, fields=None, giu=600):
    u = VND + bang + "?q=" + urllib.parse.quote(q, safe=":~,.-") + f"&size={size}&page=1"
    if sort:
        u += "&sort=" + sort
    if fields:
        u += "&fields=" + fields
    return tai(u, giu)["data"]


def nhieu(ham, ds, luong=8):
    """Gọi ham(x) song song cho từng x. Trả về {x: kết quả}, bỏ những x lỗi dữ liệu."""
    kq = {}
    with cf.ThreadPoolExecutor(luong) as p:
        viec = {p.submit(ham, x): x for x in ds}
        for v in cf.as_completed(viec):
            try:
                kq[viec[v]] = v.result()
            except KhongCoMang:
                raise
            except Exception:
                kq[viec[v]] = None
    return kq


# ---------- Giá ----------
def gia_lich_su(ma, tu=None, giu=600):
    """[{ngay, dong_cua, dieu_chinh, gtgd}] theo đồng, cũ tới mới."""
    tu = tu or LUAT["loc"]["gia_tu"]
    if ma == "VNINDEX":
        d = vnd("vnmarket_prices", f"code:VNINDEX~date:gte:{tu}", 2000, "date:asc", "date,close,nmValue", giu)
        return [dict(ngay=x["date"], dong_cua=x["close"], dieu_chinh=x["close"], gtgd=x.get("nmValue") or 0) for x in d]
    d = vnd("stock_prices", f"code:{ma}~date:gte:{tu}", 2000, "date:asc", "date,close,adClose,nmValue", giu)
    return [dict(ngay=x["date"], dong_cua=round(x["close"] * 1000), dieu_chinh=round(x["adClose"] * 1000, 2),
                 gtgd=x.get("nmValue") or 0) for x in d if x.get("close")]


def luu_gia(ma, giu=0):
    """Tải lại toàn bộ lịch sử (giá điều chỉnh thay đổi mỗi khi chia cổ tức) rồi ghi data/gia/MÃ.csv"""
    d = gia_lich_su(ma, giu=giu)
    if not d:
        raise ValueError(f"Không có giá của {ma}. Kiểm tra lại mã.")
    (DATA / "gia").mkdir(parents=True, exist_ok=True)
    with open(DATA / "gia" / f"{ma}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ngay", "dong_cua", "dieu_chinh", "gtgd"])
        for x in d:
            w.writerow([x["ngay"], x["dong_cua"], x["dieu_chinh"], round(x["gtgd"])])
    return d


def doc_gia(ma):
    """Đọc data/gia/MÃ.csv; chưa có thì tải về."""
    tep = DATA / "gia" / f"{ma}.csv"
    if not tep.exists():
        return luu_gia(ma)
    with open(tep, encoding="utf-8") as f:
        return [dict(ngay=x["ngay"], dong_cua=float(x["dong_cua"]), dieu_chinh=float(x["dieu_chinh"]),
                     gtgd=float(x["gtgd"])) for x in csv.DictReader(f)]


def khop_ngay(mas, tu=None):
    """Xếp giá điều chỉnh của nhiều mã theo lịch phiên VN-Index. Phiên thiếu thì giữ giá liền trước."""
    vni = [x for x in doc_gia("VNINDEX") if not tu or x["ngay"] >= str(tu)]
    ngay = [x["ngay"] for x in vni]
    kq = {"VNINDEX": [x["dieu_chinh"] for x in vni]}
    for m in mas:
        d = {x["ngay"]: x["dieu_chinh"] for x in doc_gia(m)}
        ds, truoc = [], None
        for n in ngay:
            truoc = d.get(n, truoc)
            ds.append(truoc)
        kq[m] = ds
    dau = max((next((i for i, g in enumerate(v) if g is not None), len(ngay)) for v in kq.values()), default=0)
    return ngay[dau:], {m: v[dau:] for m, v in kq.items()}


def _ssi(m):
    x = tai(SSI + m, giu=20, lan=1, cho=6)["data"]
    n = str(x["tradingDate"])
    return dict(gia=float(x["matchedPrice"] or 0), ngay=f"{n[:4]}-{n[4:6]}-{n[6:8]}", luc="", nguon="SSI")


def _vndirect(m):
    x = tai(VND + f"stock_intraday_latest?q=code:{m}&size=1&sort=time:desc", giu=20, lan=2, cho=8)["data"][0]
    return dict(gia=round(x["last"] * 1000), ngay=x["tradingDate"], luc=x["time"][:5], nguon="VNDirect")


def _dnse(m):
    n = int(time.time()) // 60 * 60 + 60
    x = tai(f"{DNSE}?from={n - 6 * 86400}&to={n}&symbol={m}&resolution=1", giu=20, lan=1, cho=8)
    l = dt.datetime.fromtimestamp(x["t"][-1], VN)
    return dict(gia=round(x["c"][-1] * 1000), ngay=str(l.date()), luc=f"{l:%H:%M}", nguon="DNSE")


def gia_song(mas):
    """Giá khớp mới nhất của từng mã: {mã: {gia (đồng), ngay, luc, nguon}}. Mã không nguồn nào có thì bỏ trống.
    Cùng ngày thì tin SSI trước (giá tức thời), rồi tới bản có giờ mới hơn."""
    def thu(ham_ma):
        ham, m = ham_ma
        try:
            x = ham(m)
            return x if x["gia"] > 0 else None
        except Exception:
            return None
    viec = [(h, m) for m in mas for h in (_ssi, _vndirect, _dnse)]
    kq = {}
    with cf.ThreadPoolExecutor(12) as p:
        for (_, m), x in zip(viec, p.map(thu, viec)):
            if x and (m not in kq or (x["ngay"], x["luc"] or "99") > (kq[m]["ngay"], kq[m]["luc"] or "99")):
                kq[m] = x
    return kq


def ca_san(so_ngay=130):
    """Giá mọi cổ phiếu HOSE trong so_ngay ngày gần nhất: {mã: [dòng cũ tới mới]}"""
    tu = hom_nay() - dt.timedelta(days=so_ngay)
    d = vnd("stock_prices", f"floor:HOSE~type:STOCK~date:gte:{tu}", 60000, None, "code,date,adClose,close,nmValue", 1800)
    kq = {}
    for x in d:
        if x.get("close"):
            kq.setdefault(x["code"], []).append(dict(ngay=x["date"], dong_cua=x["close"] * 1000,
                                                     dieu_chinh=x["adClose"] * 1000, gtgd=x.get("nmValue") or 0))
    for v in kq.values():
        v.sort(key=lambda y: y["ngay"])
    return kq


# ---------- Danh sách và ngành ----------
def vn30():
    """30 mã VN30 hiện tại; mất mạng hoặc nguồn trả danh sách trống (hay gặp ban đêm) thì đọc data/vn30.csv"""
    try:
        ds = sorted(x["stockSymbol"] for x in tai(SSI + "group/VN30", 3600)["data"] or [] if x["stockType"] == "s")
    except (KhongCoMang, KeyError):
        ds = []
    if ds:
        return ds
    with open(DATA / "vn30.csv", encoding="utf-8") as f:
        return [x["ma"] for x in csv.DictReader(f)]


def nganh():
    """{mã: (mã ngành, tên ngành)} đọc từ data/nganh.csv"""
    with open(DATA / "nganh.csv", encoding="utf-8") as f:
        return {x["ma"]: (x["ma_nganh"], x["ten_nganh"]) for x in csv.DictReader(f)}


# ---------- Báo cáo tài chính và định giá ----------
def dinh_gia_lich_su(ma, loai="PRICE_TO_EARNINGS", nam=3):
    """Các giá trị P/E (hoặc P/B) mỗi phiên trong 3 năm, cũ tới mới."""
    tu = hom_nay() - dt.timedelta(days=365 * nam + 3)
    ma_so = {"PRICE_TO_EARNINGS": 51006, "PRICE_TO_BOOK": 51012}[loai]
    d = vnd("ratios", f"code:{ma}~itemCode:{ma_so}~reportDate:gte:{tu}", 2000, "reportDate:asc", "reportDate,value", 21600)
    return [(x["reportDate"], x["value"]) for x in d if x.get("value") and x["value"] > 0]


def chi_so(ma):
    """Các chỉ số mới nhất của một mã: {mã chỉ số: (giá trị, ngày)}"""
    d = vnd("ratios", f"code:{ma}~reportDate:gte:{hom_nay() - dt.timedelta(days=200)}", 9000, "reportDate:asc",
            "ratioCode,reportDate,value", 21600)
    return {x["ratioCode"]: (x["value"], x["reportDate"]) for x in d if x.get("value") is not None}


def bao_cao_quy(ma, tu="2023-01-01"):
    """{ngày cuối quý: {mã dòng: đồng, 'ngay_cong_bo': ...}} của báo cáo hợp nhất."""
    d = vnd("financial_statements", f"code:{ma}~reportType:QUARTER~fiscalDate:gte:{tu}", 20000, "fiscalDate:asc",
            "itemCode,fiscalDate,numericValue,createdDate,modelType", 21600)
    kq = {}
    for x in d:
        q = kq.setdefault(x["fiscalDate"], {})
        if x.get("numericValue") is not None:
            q[int(x["itemCode"])] = x["numericValue"]
        if int(x["modelType"]) in (2, 90, 102, 412) and x.get("createdDate"):
            q["ngay_cong_bo"] = x["createdDate"][:10]
    return dict(sorted(kq.items()))


def lai_cac_quy(mas=None, tu="2024-12-31"):
    """Lãi công ty mẹ theo quý của nhiều mã: {mã: {quý: (đồng, ngày công bố)}}"""
    loc = f"code:{','.join(mas)}~" if mas else ""
    d = vnd("financial_statements", f"{loc}reportType:QUARTER~itemCode:23000~fiscalDate:gte:{tu}", 60000, None,
            "code,fiscalDate,numericValue,createdDate", 21600)
    kq = {}
    for x in d:
        kq.setdefault(x["code"], {})[x["fiscalDate"]] = (x["numericValue"] or 0, x["createdDate"][:10])
    return kq


def tang_truong_9t(q):
    """Lãi 9 tháng 2026 so với 9 tháng 2025. None nếu thiếu quý hoặc năm trước lỗ."""
    a = [q.get(f"2025-{k}", (None,))[0] for k in ("03-31", "06-30", "09-30")]
    b = [q.get(f"2026-{k}", (None,))[0] for k in ("03-31", "06-30", "09-30")]
    if None in a or None in b or sum(a) <= 0:
        return None
    return sum(b) / sum(a) - 1


# ---------- Dòng tiền ----------
def khoi_ngoai(ma, ngay=95):
    d = vnd("foreigns", f"code:{ma}~tradingDate:gte:{hom_nay() - dt.timedelta(days=ngay)}", 200, "tradingDate:asc",
            "tradingDate,netVal", 1800)
    return [(x["tradingDate"], x["netVal"] or 0) for x in d]


def tu_doanh(ma, ngay=40):
    d = vnd("proprietary_trading", f"code:{ma}~date:gte:{hom_nay() - dt.timedelta(days=ngay)}", 200, "date:asc",
            "date,netVal", 1800)
    return [(x["date"], x["netVal"] or 0) for x in d]


def cong_bo(ma, n=8):
    """Thông tin công ty đã công bố gần nhất: [(ngày, tiêu đề, link)]"""
    d = vnd("news", f"tagCodes:{ma}~newsGroup:disclosure,rights_disclosure~locale:VN", n, "newsDate:desc~newsTime:desc",
            None, 1800)
    ra = []
    for x in d:
        t = x.get("attachments") or []
        ra.append((x["newsDate"], x["newsTitle"].strip(), (t[0].get("url") if t else "") or ""))
    return ra


def cong_bo_thang_1_nam_ngoai(ma):
    """Công ty đã công bố gì từ 1/1 tới 31/1 năm trước: gợi ý sự kiện nào kịp ra trong khung của nhóm."""
    n = LUAT["lich"]["ket_thuc"].year - 1
    d = vnd("news", f"tagCodes:{ma}~newsGroup:disclosure,rights_disclosure~newsDate:gte:{n}-01-01~newsDate:lte:{n}-01-31~locale:VN",
            60, "newsDate:asc", None, 86400)
    return [(x["newsDate"], x["newsTitle"].strip()) for x in d]
