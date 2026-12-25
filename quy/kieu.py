"""Kiểu chữ, màu và vài hàm tiện dùng chung cho hai file Excel."""
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

CHU = "Calibri"
DAM, NEN, NHAT, NHAP, CANH = "1F4E46", "1F4E46", "E8F0EE", "FFF8DC", "B3261E"
VIEN = Border(bottom=Side(style="thin", color="D5DEDB"))


def tieu_de(ws, chu, phu=None):
    ws["A1"] = chu
    ws["A1"].font = Font(name=CHU, size=15, bold=True, color=DAM)
    if phu:
        ws["A2"] = phu
        ws["A2"].font = Font(name=CHU, size=10, italic=True, color="5F6F6B")
    ws.sheet_view.showGridLines = False


def dau_bang(ws, hang, cot, ds, cao=32):
    for i, t in enumerate(ds):
        o = ws.cell(hang, cot + i, t)
        o.font = Font(name=CHU, bold=True, color="FFFFFF", size=10)
        o.fill = PatternFill("solid", fgColor=NEN)
        o.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
    ws.row_dimensions[hang].height = cao


def o(ws, vi_tri, gt, dang=None, nhap=False, dam=False, mau=None, canh=None):
    """Ghi một ô. nhap=True: số do người hoặc máy nhập (chữ xanh, nền vàng). Còn lại là công thức (chữ đen)."""
    c = ws[vi_tri] if isinstance(vi_tri, str) else ws.cell(*vi_tri)
    c.value = gt
    c.font = Font(name=CHU, size=10, bold=dam, color=mau or ("1D4ED8" if nhap else "000000"))
    if nhap:
        c.fill = PatternFill("solid", fgColor=NHAP)
    if dang:
        c.number_format = dang
    if canh:
        c.alignment = Alignment(horizontal=canh, wrap_text=True, vertical="top")
    c.border = VIEN
    return c


def rong(ws, ds):
    for i, r in enumerate(ds, 1):
        ws.column_dimensions[get_column_letter(i)].width = r


def ghi_chu(ws, vi_tri, chu, den=None):
    ws[vi_tri] = chu
    ws[vi_tri].font = Font(name=CHU, size=10, color="5F6F6B")
    ws[vi_tri].alignment = Alignment(wrap_text=True, vertical="top")
    if den:
        ws.merge_cells(f"{vi_tri}:{den}")


SO0, SO1, SO2, PT1, PT2 = '#,##0;[Red]-#,##0;"-"', '#,##0.0;[Red]-#,##0.0;"-"', "0.00", "0.0%;[Red]-0.0%", "0.00%;[Red]-0.00%"
NGAY = "dd/mm/yyyy"
