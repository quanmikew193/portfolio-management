"""Một cửa cho mọi lệnh:  python -m quy <lệnh>.  Gõ  python -m quy  để xem danh sách."""
import datetime as dt
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

DANH_SACH = """Cách gọi: python -m quy <lệnh> [tham số]

  Hằng ngày
    tu-dong                             làm hết việc máy làm được lúc này: rủi ro trong phiên, chốt ngày sau phiên
    lich [tên hoặc vai]                 việc của mình, ví dụ: lich huy, lich broker
    rui-ro [FPT=45.200 ...]             14:15, kiểm tra điểm cắt, dựng model/rui-ro.xlsx; thêm giá tự đọc nếu máy báo giá cũ
    chot [2026-12-28]                   15:30, ghi giá trị quỹ cuối ngày
    bang                                cập nhật bảng điều khiển của nhóm

  Tìm và viết hồ sơ
    loc co-dinh | tet | nguoc-dong      ba bộ lọc
    ma FPT                              bảng số liệu một mã
    ho-so FPT 2                         tạo hồ sơ (0 = cố định, 1 2 3 = nhịp)
    dinh-gia FPT 2                      model định giá Excel

    backtest nguoc-dong | tet [giam=-0.25 ...] [--luoi] [--thi]
                                        thử chiến lược trên quá khứ; --luoi: đổi từng ngưỡng; --thi: mở đoạn 2024 tới nay

  Danh mục và lệnh
    chia-tien MÃ MÃ ... [--co-dinh]     chia tiền cho các mã đã chọn, ra số cổ phiếu
    ro FPT=800 VNM=40tr ...             thử rổ cố định: beta, CAPM, VaR, tương quan
    thu-lenh FPT 1000 47100 2 [--ghi]   kiểm tra trước khi mua; --ghi: chép vào hồ sơ
    ghi-lenh MUA FPT 1000 47100 2 "lý do" [ảnh bằng chứng] [giờ] [ngày]
    kiem-tra                            soát sổ lệnh theo luat.toml
    gia                                 làm mới giá của các mã đang dùng
    excel                               dựng lại model/danh-muc-500tr.xlsx

  Khác
    viec 1                              danh sách tích của giai đoạn 0 tới 5
    cai-dat                             thử máy này chạy được chưa
"""


def so_(x):
    """1000, 1.000, 47100, 47.100, 47,1 -> số. Giá dưới 1000 hiểu là nghìn đồng."""
    x = str(x).strip()
    if x.count(".") and all(len(p) == 3 for p in x.split(".")[1:]):
        x = x.replace(".", "")
    return float(x.replace(",", "."))


def gia_(x):
    g = so_(x)
    return g * 1000 if g < 1000 else g


def nhip_(x):
    x = str(x).lower().replace("nhip-", "").replace("nhịp-", "")
    if x in ("co-dinh", "cố-định", "0"):
        return 0
    if x in ("1", "2", "3"):
        return int(x)
    raise SystemExit("Nhịp phải là 0 (cố định), 1, 2 hoặc 3.")


def cai_dat():
    import importlib.util as iu
    from . import nguon
    ok = lambda b: "✅" if b else "❌"
    ra = [f"{ok(sys.version_info >= (3, 11))} Python {sys.version.split()[0]} (cần từ 3.11)", f"{ok(iu.find_spec('openpyxl'))} openpyxl (chỉ cần cho Excel; thiếu thì chạy: python -m pip install openpyxl)"]
    for ten, f in (("VNDirect (giá, báo cáo)", lambda: nguon.gia_lich_su("VNINDEX", giu=0)[-1]), ("Giá trong phiên", lambda: nguon.gia_song(["FPT"])["FPT"])):
        try:
            x = f()
            ra.append(f"✅ {ten}: " + (f"{x['ngay']} {x['luc']} FPT {x['gia']:.0f}, nguồn {x['nguon']}" if "gia" in x else f"{x['ngay']} VN-Index {x['dong_cua']}"))
        except Exception as e:
            ra.append(f"❌ {ten}: " + ("chưa mở mạng cho api-finfo.vndirect.com.vn và services.entrade.com.vn" if isinstance(e, KeyError) else str(e).splitlines()[0]))
    return "\n".join(ra)


def lam_moi_gia():
    from . import danhmuc, nguon
    from .excel import UNG_VIEN
    mas = sorted(set(UNG_VIEN) | {x["ma"] for x in danhmuc.doc_lenh()} | {t.stem for t in (nguon.DATA / "gia").glob("*.csv")} | {"VNINDEX"})
    nguon.nhieu(nguon.luu_gia, mas)
    return f"Đã làm mới giá {len(mas)} mã tới {nguon.doc_gia('VNINDEX')[-1]['ngay']}."


def main(a):
    if not a or a[0] in ("-h", "--help", "giup"):
        return DANH_SACH
    l, a = a[0].lower(), a[1:]
    if l == "cai-dat":
        return cai_dat()
    if l == "lich":
        from .lich import in_lich
        return in_lich(a[0] if a else None)
    if l == "viec":
        from .lich import bang_viec
        return bang_viec(a[0])
    if l == "gia":
        return lam_moi_gia()
    if l == "loc":
        from .loc import BO_LOC
        if not a or a[0] not in BO_LOC:
            return "Chọn một trong ba: " + ", ".join(BO_LOC)
        return BO_LOC[a[0]]()[0]
    if l == "ma":
        from .ma import bang_ma
        return bang_ma(a[0])
    if l == "ho-so":
        from .hoso import tao
        from .luat import GOC
        t, moi, _ = tao(a[0], nhip_(a[1]))
        return f"{'Đã tạo' if moi else 'Đã có sẵn, không ghi đè'}: {t.relative_to(GOC).as_posix()}\nBảng số liệu mới nhất nằm trong ho-so/so-lieu/."
    if l == "dinh-gia":
        from .dinhgia import tao
        return tao(a[0], nhip_(a[1]) if len(a) > 1 else 2)[1]
    if l == "backtest":
        from .backtest import lam
        cho = [x for x in a if not x.startswith("--")]
        return lam(cho[0] if cho else "", cho[1:], luoi="--luoi" in a, thi="--thi" in a)[0]
    if l == "chia-tien":
        from .chiatien import lam
        return lam([x for x in a if not x.startswith("--")], co_dinh="--co-dinh" in a)[0]
    if l == "ro":
        from .ro import doc_ro, in_ro
        return in_ro(doc_ro(a))
    if l == "thu-lenh":
        from .danhmuc import thu_lenh
        ghi, a = "--ghi" in a, [x for x in a if x != "--ghi"]
        ma, sl, g, n = a[0].upper(), int(so_(a[1])), gia_(a[2]), nhip_(a[3] if len(a) > 3 else 0)
        chu, loi = thu_lenh(ma, sl, g, "co-dinh" if n == 0 else "active", n)
        if ghi:
            from .hoso import ghi_c
            from .luat import GOC
            chu += f"\n\nĐã chép vào {ghi_c(ma, sl, g, n).relative_to(GOC).as_posix()}, mục C."
        return chu
    if l == "ghi-lenh":
        from . import danhmuc as d
        from .luat import LUAT, bay_gio, so
        chieu, ma, sl, g, n = a[0].upper().replace("BÁN", "BAN"), a[1].upper(), int(so_(a[2])), gia_(a[3]), nhip_(a[4])
        if chieu not in ("MUA", "BAN", "CO-TUC"):
            return "Chiều phải là MUA, BAN hoặc CO-TUC."
        gio = a[7] if len(a) > 7 and a[7] else f"{bay_gio():%H:%M}"
        ngay = a[8] if len(a) > 8 else str(bay_gio().date())
        x = dict(ngay=ngay, gio=gio, phan="co-dinh" if n == 0 else "active", nhip=n, ma=ma, chieu=chieu, so_luong=sl, gia=int(g), phi=0 if chieu == "CO-TUC" else round(sl * g * LUAT["phi"]["mua" if chieu == "MUA" else "ban"]),
                 nguoi=LUAT["nhom"]["broker"], ly_do=a[5] if len(a) > 5 else "", bang_chung=a[6] if len(a) > 6 else "")
        truoc = set(d.kiem_tra())
        thu = d.doc_lenh() + [dict(x, ngay=dt.date.fromisoformat(ngay), gia=float(g), phi=float(x["phi"]))]
        moi = [e for e in d.kiem_tra(thu) if e not in truoc and not e.startswith("Danh mục cố định mới có")]
        d.ghi_lenh(x)
        return f"Đã ghi vào data/lenh.csv: {chieu} {so(sl)} {ma} giá {so(g)}, phí {so(x['phi'])} đồng.\nTiền mặt còn {so(d.tien_mat(d.doc_lenh()))} đồng." + ("\n\n❌ Lệnh này vướng luật:\n" + "\n".join("- " + e for e in moi) if moi else "\n✅ Đúng luật.")
    if l == "rui-ro":
        from .tudong import rui_ro
        return rui_ro(tay={x.split("=")[0].upper(): gia_(x.split("=")[1]) for x in a if "=" in x})
    if l == "tu-dong":
        from .tudong import chay
        return chay()
    if l == "chot":
        from .danhmuc import chot
        return chot(dt.date.fromisoformat(a[0]) if a else None)
    if l == "kiem-tra":
        from .danhmuc import doc_lenh, kiem_tra
        loi = kiem_tra()
        return f"✅ Sổ lệnh sạch, {len(doc_lenh())} lệnh." if not loi else "❌ Có chỗ sai luật:\n" + "\n".join("- " + x for x in loi)
    if l == "excel":
        from .excel import tao
        t, vd = tao()
        return f"Đã dựng {t.name} trong thư mục model." + (" ⚠️ Đang dùng rổ VÍ DỤ vì chưa có lệnh cố định." if vd else "")
    if l == "bang":
        from .bang import tao
        return tao()
    return f"Không có lệnh '{l}'.\n\n{DANH_SACH}"


if __name__ == "__main__":
    try:
        print(main(sys.argv[1:]))
    except IndexError:
        print("Thiếu tham số.\n\n" + DANH_SACH)
        sys.exit(2)
    except Exception as e:
        from .nguon import KhongCoMang
        if isinstance(e, KhongCoMang):
            print(e)
            sys.exit(3)
        raise
