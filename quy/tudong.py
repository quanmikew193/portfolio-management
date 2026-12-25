"""Việc máy tự làm mỗi phiên. GitHub gọi theo giờ, ai cũng gọi tay được: python -m quy tu-dong

Trong phiên: lấy giá, kiểm tra điểm cắt, dựng model rủi ro. Sau phiên: chốt ngày, dựng cả hai model. Lúc nào cũng cập nhật bảng điều khiển.
"""
from . import danhmuc as d
from .luat import GOC, LUAT, bay_gio, la_phien, ng

TIN = GOC / "ket-qua" / "rui-ro-gan-nhat.md"


def rui_ro(tay=None, luc=None):
    """Kiểm tra điểm cắt, ghi kết quả ra ket-qua/rui-ro-gan-nhat.md và dựng model/rui-ro.xlsx từ cùng một lần lấy giá."""
    luc, lenh = luc or bay_gio(), d.doc_lenh()
    if not lenh:
        return d.rui_ro(lenh)[0]
    kq = d.lay_gia(lenh, luc, tay)
    chu = d.rui_ro(lenh, luc=luc, kq=kq)[0]
    TIN.parent.mkdir(exist_ok=True)
    TIN.write_text(chu + "\n", encoding="utf-8")
    try:
        from .ruiro import tao
    except ModuleNotFoundError:
        return chu + "\n\nChưa dựng được file Excel vì máy thiếu openpyxl: python -m pip install openpyxl"
    return chu + ("\n\nĐã dựng model/rui-ro.xlsx." if tao(lenh, kq, luc) else "")


def backtest_tuan():
    """Sáng thứ Bảy: thử lại hai bộ lọc với ngưỡng đang dùng. Không tính vào số lần thử vì không đổi gì."""
    from .backtest import lam
    chu = "\n\n---\n\n".join(lam(x, thi=True, ghi=False)[0] for x in ("nguoc-dong", "tet"))
    t = GOC / "ket-qua" / "backtest-gan-nhat.md"
    t.write_text(chu + "\n", encoding="utf-8")
    return "Đã thử lại hai bộ lọc: ket-qua/backtest-gan-nhat.md"


def chay(luc=None):
    from .bang import tao as bang
    luc = luc or bay_gio()
    n, gio, ra = luc.date(), f"{luc:%H:%M}", []
    if not (la_phien(n) and LUAT["lich"]["bat_dau"] <= n <= LUAT["lich"]["ket_thuc"]):
        ra.append(f"{ng(n)} không phải phiên giao dịch của nhóm, chỉ cập nhật bảng điều khiển.")
        if n.weekday() == 5 and gio < "12:00":
            try:
                ra.append(backtest_tuan())
            except (Exception, SystemExit) as e:
                ra.append(f"Chưa thử lại được bộ lọc: {e}")
    elif gio < "09:20":
        ra.append("Chưa tới giờ giao dịch, chỉ cập nhật bảng điều khiển.")
    elif gio < "15:10":
        ra.append(rui_ro(luc=luc))
    else:
        from .__main__ import lam_moi_gia
        from .excel import tao as excel
        loi = d.kiem_tra()
        ra += ["❌ Sổ lệnh có chỗ sai luật:\n" + "\n".join("- " + x for x in loi) if loi else "✅ Sổ lệnh sạch.", lam_moi_gia(), d.chot(n), rui_ro(luc=luc), f"Đã dựng model/{excel()[0].name}."]
    return "\n\n".join(ra + [bang()])
