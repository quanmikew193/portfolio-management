"""Các phép tính rủi ro. Mỗi hàm có công thức Excel tương đương ghi bên cạnh."""
import math
import statistics as st


def loi_suat(gia):
    """Lợi suất ngày. Excel: =B3/B2-1"""
    return [gia[i] / gia[i - 1] - 1 for i in range(1, len(gia))]


def beta(r, m):
    """Excel: =SLOPE(lợi suất mã; lợi suất VN-Index)"""
    tb_r, tb_m = st.fmean(r), st.fmean(m)
    return sum((a - tb_r) * (b - tb_m) for a, b in zip(r, m)) / sum((b - tb_m) ** 2 for b in m)


def tuong_quan(a, b):
    """Excel: =CORREL(a; b)"""
    return st.correlation(a, b)


def phan_vi(ds, p):
    """Excel: =PERCENTILE.INC(ds; p)"""
    s = sorted(ds)
    k = (len(s) - 1) * p
    i = math.floor(k)
    return s[i] if i + 1 >= len(s) else s[i] + (s[i + 1] - s[i]) * (k - i)


def var_lich_su(r, gia_tri, p=0.01):
    """VaR lịch sử một ngày, trả về số dương (đồng)."""
    return max(0.0, -phan_vi(r, p) * gia_tri)


def thieu_hut(r, gia_tri, p=0.01):
    """Lỗ trung bình ở những ngày tệ hơn VaR (expected shortfall)."""
    nguong = phan_vi(r, p)
    xau = [x for x in r if x <= nguong]
    return -st.fmean(xau) * gia_tri


def do_lech(r):
    """Độ lệch chuẩn tổng thể. Excel: =STDEV.P(...)"""
    return st.pstdev(r)


def capm(b, rf, erp):
    """Lợi nhuận kỳ vọng một năm = Rf + beta × phần bù rủi ro"""
    return rf + b * erp


def sut_giam(gia):
    """Mức giảm lớn nhất từ một đỉnh bất kỳ."""
    dinh, xau = gia[0], 0.0
    for g in gia:
        dinh = max(dinh, g)
        xau = min(xau, g / dinh - 1)
    return xau


def rsi(gia, n=14):
    """RSI kiểu Wilder."""
    if len(gia) <= n:
        return None
    d = [gia[i] - gia[i - 1] for i in range(1, len(gia))]
    len_, xuong = st.fmean(max(x, 0) for x in d[:n]), st.fmean(max(-x, 0) for x in d[:n])
    for x in d[n:]:
        len_ = (len_ * (n - 1) + max(x, 0)) / n
        xuong = (xuong * (n - 1) + max(-x, 0)) / n
    return 100.0 if xuong == 0 else 100 - 100 / (1 + len_ / xuong)


def ty_trong(gia_tri):
    tong = sum(gia_tri.values())
    return {k: v / tong for k, v in gia_tri.items()}


def loi_suat_ro(trong, r):
    """Lợi suất rổ mỗi ngày với tỷ trọng hôm nay. Excel: =SUMPRODUCT(tỷ trọng; lợi suất các mã)"""
    n = len(next(iter(r.values())))
    return [sum(w * r[m][i] for m, w in trong.items()) for i in range(n)]
