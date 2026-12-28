"""Chạy:  python -m unittest -q   (không cần mạng, dưới 5 giây)"""
import datetime as dt
import pathlib
import statistics
import tempfile
import unittest
from unittest import mock

import openpyxl

from quy import danhmuc as d
from quy import lich, nguon, ruiro, tinh, tudong
from quy.__main__ import gia_, nhip_, so_
from quy.luat import GOC, LUAT, cong_phien, la_phien, pt, so

D = dt.date
VN30 = ["FPT", "VNM", "SAB", "MWG", "HPG", "VJC", "MSN", "GAS", "BSR", "GVR", "VCB", "CTG", "VHM"]


def lenh(ngay, phan, nhip, ma, chieu, sl, gia, ly_do="có lý do"):
    phi = 0 if chieu == "CO-TUC" else round(sl * gia * LUAT["phi"]["mua" if chieu == "MUA" else "ban"])
    return dict(ngay=ngay, gio="10:00", phan=phan, nhip=nhip, ma=ma, chieu=chieu, so_luong=sl, gia=float(gia), phi=float(phi), nguoi=LUAT["nhom"]["pm"], ly_do=ly_do, bang_chung="")


CO_DINH = [lenh(D(2026, 12, 28), "co-dinh", 0, m, "MUA", s, g) for m, s, g in (("FPT", 800, 47000), ("VNM", 600, 60000), ("SAB", 800, 48000), ("MWG", 500, 75000), ("GAS", 500, 67000))]


@mock.patch.object(nguon, "vn30", lambda: VN30)
class SoLenh(unittest.TestCase):
    def co(self, ds, chu):
        loi = d.kiem_tra(ds)
        self.assertTrue(any(chu in x for x in loi), f"không bắt được '{chu}', chỉ thấy: {loi}")

    def test_so_sach(self):
        self.assertEqual(d.kiem_tra(CO_DINH), [])
        self.assertEqual(d.kiem_tra(CO_DINH + [lenh(D(2027, 1, 6), "active", 2, "PVT", "MUA", 2000, 20000)]), [])

    def test_bat_loi(self):
        self.co(CO_DINH[:4], "mới có 4 mã")
        self.co(CO_DINH + [lenh(D(2026, 12, 28), "co-dinh", 0, "PNJ", "MUA", 300, 90000)], "không thuộc VN30")
        self.co(CO_DINH + [lenh(D(2026, 12, 29), "co-dinh", 0, "HPG", "MUA", 1500, 18000)], "đúng 28/12")
        self.co(CO_DINH + [lenh(D(2027, 1, 5), "co-dinh", 0, "FPT", "BAN", 800, 50000)], "không cho bán danh mục cố định")
        self.co([lenh(D(2027, 1, 6), "active", 2, "VCB", "MUA", 700, 60000)], "bị cấm")
        self.co([lenh(D(2027, 1, 6), "active", 2, "VHM", "MUA", 400, 100000)], "bị cấm")
        self.co([lenh(D(2027, 1, 6), "active", 2, "CTG", "MUA", 1200, 35000)], "bị cấm")
        self.assertEqual(d.kiem_tra([lenh(D(2027, 1, 13), "active", 3, "CTG", "MUA", 1200, 35000)]), [])
        self.co([lenh(D(2027, 1, 8), "active", 2, "FPT", "MUA", 1000, 47000)], "chỉ mua ngày 6/1")
        self.co([lenh(D(2027, 1, 6), "active", 2, "FPT", "MUA", 1300, 47000)], "quá mức")
        self.co([lenh(D(2027, 1, 6), "active", 2, "FPT", "MUA", 1050, 47000)], "chia hết cho 100")
        self.co([lenh(D(2027, 1, 6), "active", 2, "FPT", "MUA", 1000, 47000, "")], "thiếu lý do")
        self.co([lenh(D(2027, 1, 6), "active", 2, m, "MUA", 1000, 30000) for m in ("FPT", "PVT", "PLX")], "tối đa 2")
        self.co([lenh(D(2026, 12, 31), "active", 1, "VJC", "MUA", 300, 150000), lenh(D(2027, 1, 18), "active", 1, "VJC", "BAN", 300, 150000)], "sau hạn")
        self.co([lenh(D(2027, 1, 6), "active", 2, "FPT", "MUA", 1000, 47000), lenh(D(2027, 1, 12), "active", 2, "FPT", "BAN", 1100, 47000)], "nhiều hơn số đang giữ")
        self.co([lenh(D(2027, 1, 6), "active", 2, "FPT", "MUA", 1000, 47000), lenh(D(2027, 1, 12), "active", 2, "FPT", "BAN", 1000, 43000), lenh(D(2027, 1, 13), "active", 3, "FPT", "MUA", 1000, 40000)], "không cho mua lại")
        self.co([lenh(D(2027, 1, 1), "active", 2, "FPT", "MUA", 1000, 47000)], "không phải phiên")
        self.co(CO_DINH + [lenh(D(2026, 12, 31), "active", 1, "MCH", "MUA", 300, 150000), lenh(D(2026, 12, 31), "active", 1, "MSN", "MUA", 700, 70000)], "luật tối đa 2")

    def test_tien_va_lai_lo_khop(self):
        ds = CO_DINH + [lenh(D(2027, 1, 6), "active", 2, "PVT", "MUA", 2400, 20000), lenh(D(2027, 1, 12), "active", 2, "PVT", "BAN", 1000, 22000), lenh(D(2027, 1, 15), "co-dinh", 0, "SAB", "CO-TUC", 800, 3000)]
        gia = dict(FPT=48000, VNM=59000, SAB=45000, MWG=76000, GAS=66000, PVT=21000)
        t = d.tinh_trang(ds, gia)
        tay = sum(v["chot"] + v["sl"] * gia[k[2]] - v["von"] for k, v in t["vt"].items())
        self.assertAlmostEqual(t["lai"], tay, places=2)
        self.assertAlmostEqual(t["tong"], t["tien"] + t["co_dinh"] + t["active"], places=2)
        self.assertEqual(t["vt"][("active", 2, "PVT")]["sl"], 1400)

    def test_cung_ma_hai_phan_tach_rieng(self):
        vt = d.vi_the(CO_DINH + [lenh(D(2027, 1, 6), "active", 2, "FPT", "MUA", 1000, 45000), lenh(D(2027, 1, 20), "active", 2, "FPT", "BAN", 1000, 50000)])
        self.assertEqual(vt[("co-dinh", 0, "FPT")]["sl"], 800)
        self.assertEqual(vt[("active", 2, "FPT")]["sl"], 0)


class DanhSachVN30(unittest.TestCase):
    def test_nguon_tra_ve_trong_thi_doc_file(self):
        with mock.patch.object(nguon, "tai", lambda *a, **k: {"data": []}):
            self.assertEqual(len(nguon.vn30()), 30)


class RuiRo(unittest.TestCase):
    ACT = [lenh(D(2027, 1, 6), "active", 2, "PVT", "MUA", 2400, 20000)]

    def chay(self, gia, luc, ds=None):
        return d.rui_ro(ds or self.ACT, gia, luc)[1]

    def test_cat_lo(self):
        self.assertEqual(self.chay({"PVT": 18700}, dt.datetime(2027, 1, 12, 14, 15)), [])
        self.assertIn("CẮT PVT: bán hết", self.chay({"PVT": 18600}, dt.datetime(2027, 1, 12, 14, 15))[0])

    def test_chua_ban_duoc(self):
        self.assertIn("ngay khi bán được (8/1)", self.chay({"PVT": 18000}, dt.datetime(2027, 1, 7, 14, 15))[0])

    def test_het_han(self):
        self.assertIn("BÁN HẾT PVT", self.chay({"PVT": 21000}, dt.datetime(2027, 1, 28, 14, 15))[0])

    def test_cau_dao(self):
        ds = CO_DINH + self.ACT
        gia = dict(FPT=40000, VNM=50000, SAB=40000, MWG=62000, GAS=55000, PVT=18700)
        self.assertTrue(self.chay(gia, dt.datetime(2027, 1, 12, 14, 15), ds)[0].startswith("DỪNG"))


class ThongKe(unittest.TestCase):
    def test_var_nhu_excel(self):
        r = [i / 1000 for i in range(-50, 51)]  # PERCENTILE(…;1%) của 101 số cách đều = số thứ 2
        self.assertAlmostEqual(tinh.phan_vi(r, 0.01), -0.049)
        self.assertAlmostEqual(tinh.var_lich_su(r, 200e6), 9.8e6, places=2)

    def test_beta(self):
        m = [0.01, -0.02, 0.015, 0.003, -0.007]
        self.assertAlmostEqual(tinh.beta([1.5 * x + 0.001 for x in m], m), 1.5)
        self.assertAlmostEqual(tinh.tuong_quan([2 * x for x in m], m), 1.0)

    def test_capm(self):
        self.assertAlmostEqual(tinh.capm(0.95, 0.0195, 0.0813), 0.0195 + 0.95 * 0.0813)

    def test_gia_trong_repo(self):
        ngay, g = nguon.khop_ngay(["FPT", "VNM"], LUAT["loc"]["gia_tu"])
        self.assertGreater(len(ngay), 740)
        self.assertEqual({len(v) for v in g.values()}, {len(ngay)})
        self.assertLess(max(abs(x) for x in tinh.loi_suat(g["FPT"])), 0.075)  # biên độ HOSE 7%
        self.assertAlmostEqual(statistics.pstdev(tinh.loi_suat(g["FPT"])), tinh.do_lech(tinh.loi_suat(g["FPT"])))


class CachViet(unittest.TestCase):
    def test_so(self):
        self.assertEqual(so(1234567.8), "1.234.568")
        self.assertEqual(pt(-0.0712), "−7,1%")
        self.assertEqual((so_("1.000"), so_("47100"), gia_("47,1"), gia_("47.100")), (1000, 47100, 47100, 47100))
        self.assertEqual((nhip_("co-dinh"), nhip_("nhip-2"), nhip_("3")), (0, 2, 3))

    def test_lich_phien(self):
        self.assertFalse(la_phien(D(2027, 1, 1)))
        self.assertEqual(cong_phien(D(2026, 12, 31), 2), D(2027, 1, 5))


class LichViec(unittest.TestCase):
    def test_lich_hop_le(self):
        ds = lich.doc_lich()
        self.assertGreater(len(ds), 60)
        lenh_co = {t.parent.name for t in (GOC / ".claude" / "skills").glob("*/SKILL.md")}
        for x in ds:
            self.assertIn(x["ten"], lich.TEN + ["Tất cả"], x)
            if x["ngay"] != "hang-ngay":
                dt.datetime.fromisoformat(f"{x['ngay']}T{x['gio']}")
            if lenh_co:
                self.assertIn(x["lenh"].lstrip("/"), lenh_co, x)

    def test_ten_va_vai(self):
        self.assertEqual(len(set(lich.TEN)), 5)
        for vai, ten in LUAT["nhom"].items():
            for go in (vai, "/" + vai, vai.upper(), ten, ten.lower(), ten.upper()):
                self.assertEqual(lich.ten_cua(go), ten, go)
        self.assertEqual(lich.ten_cua("Data 1"), LUAT["nhom"]["data1"])
        self.assertEqual({x["ten"] for x in lich.doc_lich()}, set(lich.TEN) | {"Tất cả"})

    def test_mua_dung_ngay_luat(self):
        mua = {x["ngay"] for x in lich.doc_lich() if x["viec"].startswith("Mua")}
        self.assertEqual(mua, {str(LUAT["lich"]["bat_dau"])} | {str(n["mua"]) for n in LUAT["nhip"].values()})
        for n in LUAT["nhip"].values():
            self.assertTrue(la_phien(n["mua"]) and la_phien(n["ban_muon_nhat"]))

    def test_tien_cong_lai(self):
        v = LUAT["von"]
        self.assertEqual(v["co_dinh"] + v["active"], v["tong"])
        self.assertEqual(v["moi_nhip"] * 3, v["active"])
        self.assertEqual(v["moi_ma_active"] * 2, v["moi_nhip"])

    def test_co_du_mau(self):
        self.assertTrue((pathlib.Path(GOC) / "mau" / "ho-so.md").exists())


class GiaCu(unittest.TestCase):
    """Lỗi nguy hiểm nhất: báo 'không phải làm gì' dựa trên giá hôm qua."""
    LUC = dt.datetime(2027, 1, 12, 14, 15)
    DS = CO_DINH + [lenh(D(2027, 1, 6), "active", 2, "PVT", "MUA", 2400, 20000)]

    def chay(self, ngay, gio, gia_pvt=20500, tay=None):
        song = {m: dict(gia=g, ngay=ngay, luc=gio, nguon="VNDirect") for m, g in dict(FPT=47000, VNM=60000, SAB=48000, MWG=75000, GAS=67000, PVT=gia_pvt).items()}
        with mock.patch.object(nguon, "gia_song", lambda mas: {m: dict(song[m]) for m in mas}):
            return d.rui_ro(self.DS, luc=self.LUC, tay=tay)[0]

    def test_gia_hom_nay(self):
        x = self.chay("2027-01-12", "14:13")
        self.assertIn("không phải làm gì", x)
        self.assertNotIn("GIÁ CŨ", x)

    def test_gia_hom_qua_thi_khong_ket_luan(self):
        x = self.chay("2027-01-11", "14:45")
        self.assertIn("CHƯA BIẾT", x)
        self.assertNotIn("không phải làm gì", x)

    def test_gia_cu_thi_khong_ra_lenh_cat(self):
        x = self.chay("2027-01-11", "14:45", gia_pvt=18000)
        self.assertNotIn("CẮT PVT", x)
        self.assertIn("đọc PVT trước", x)

    def test_gia_cu_thi_khong_keo_cau_dao(self):
        song = dict(FPT=30000, VNM=40000, SAB=35000, MWG=50000, GAS=45000, PVT=18000)
        with mock.patch.object(nguon, "gia_song", lambda mas: {m: dict(gia=song[m], ngay="2027-01-11", luc="14:45", nguon="VNDirect") for m in mas}):
            x = d.rui_ro(self.DS, luc=self.LUC)[0]
            self.assertNotIn("DỪNG", x)
            self.assertIn("quá mốc dừng", x)
            self.assertIn("DỪNG", d.rui_ro(self.DS, luc=self.LUC, tay=song)[0])

    def test_het_han_nhip_van_phai_ban_du_gia_cu(self):
        ds = [dict(x, nhip=1) if x["phan"] == "active" else x for x in self.DS]
        with mock.patch.object(nguon, "gia_song", lambda mas: {m: dict(gia=50000, ngay="2027-01-14", luc="14:45", nguon="VNDirect") for m in mas}):
            self.assertIn("BÁN HẾT PVT", d.rui_ro(ds, luc=dt.datetime(2027, 1, 15, 14, 15))[0])

    def test_gia_cham_30_phut(self):
        self.assertIn("CHƯA BIẾT", self.chay("2027-01-12", "13:40"))

    def test_nhap_tay_sua_duoc(self):
        tay = dict(FPT=47000, VNM=60000, SAB=48000, MWG=75000, GAS=67000, PVT=18500)
        x = self.chay("2027-01-11", "14:45", tay=tay)
        self.assertNotIn("CHƯA BIẾT", x)
        self.assertIn("CẮT PVT", x)

    def test_phut_khop_lenh_bo_gio_nghi_trua(self):
        self.assertEqual(d.phut_khop_lenh("11:29", "13:05"), 6)
        self.assertEqual(d.phut_khop_lenh("14:29", "15:30"), 16)

    def test_truoc_gio_mo_cua_va_ngay_nghi(self):
        kq = dict(PVT=dict(gia=1, ngay="2027-01-11", luc="14:45", nguon=""))
        self.assertEqual(d.gia_cu(kq, dt.datetime(2027, 1, 12, 8, 30)), [])
        self.assertEqual(d.gia_cu(kq, dt.datetime(2027, 1, 16, 14, 15)), [])
        self.assertEqual(d.gia_cu(kq, dt.datetime(2027, 1, 12, 9, 30)), ["PVT"])


class TuDong(unittest.TestCase):
    """Model rủi ro tự dựng và lịch máy tự chạy."""
    LUC = dt.datetime(2027, 1, 12, 14, 15)
    PVT = [lenh(D(2027, 1, 6), "active", 2, "PVT", "MUA", 2400, 20000)]
    KQ = {m: dict(gia=g, ngay="2027-01-12", luc="14:13", nguon="VNDirect") for m, g in dict(FPT=47000, VNM=60000, SAB=48000, MWG=75000, GAS=67000, PVT=18000).items()}

    def dung(self, ds):
        with tempfile.TemporaryDirectory() as t:
            tep = ruiro.tao(ds, self.KQ, self.LUC, pathlib.Path(t) / "x.xlsx")
            return tep and [[c.value for c in r] for r in openpyxl.load_workbook(tep).worksheets[0].iter_rows()]

    def test_du_ma_va_tien_mat(self):
        o = self.dung(CO_DINH + self.PVT)
        self.assertEqual([r[0] for r in o[17:23]], ["PVT", "FPT", "GAS", "MWG", "SAB", "VNM"])
        self.assertEqual(o[12][1], d.tien_mat(CO_DINH + self.PVT))
        self.assertEqual(o[17][11].date(), D(2027, 1, 8))

    def test_chua_co_active_hoac_co_dinh(self):
        self.assertEqual(self.dung(CO_DINH)[17][0], "chưa mua mã active nào")
        self.assertIsNone(self.dung(self.PVT))

    def test_gio_nao_viec_nay(self):
        with mock.patch.object(tudong, "rui_ro", lambda luc: "RỦI RO"), mock.patch.object(d, "chot", lambda n: "CHỐT"), mock.patch.object(d, "kiem_tra", lambda: []), \
                mock.patch("quy.__main__.lam_moi_gia", lambda: "GIÁ"), mock.patch("quy.excel.tao", lambda: (pathlib.Path("x"), 0)), mock.patch("quy.bang.tao", lambda: "BẢNG"):
            chay = lambda *a: tudong.chay(dt.datetime(2027, 1, *a))
            for luc, co in (((12, 14, 7), "RỦI RO"), ((12, 15, 50), "CHỐT"), ((12, 7, 30), "Chưa tới giờ"), ((16, 14, 7), "không phải phiên")):
                self.assertIn(co, chay(*luc))
                self.assertIn("BẢNG", chay(*luc))
            self.assertNotIn("CHỐT", chay(12, 14, 7))


if __name__ == "__main__":
    unittest.main()


class BacktestVaChiaTien(unittest.TestCase):
    TS = dict(cat=0.07, giu=5, chot=0.0)

    def test_cho_hai_phien_moi_ban(self):
        from quy.backtest import mot_lenh
        a = [[100, 100, 30]] * 2 + [[100, 90, 30], [90, 90, 30]] + [[90, 90, 30]] * 8  # mua phiên 1, lỗ ngay phiên 2
        self.assertEqual(mot_lenh(a, 1, self.TS)[0], 3)

    def test_nam_san_thi_khong_ban_duoc(self):
        from quy.backtest import mot_lenh
        a = [[100, 100, 30]] * 3 + [[93, 93, 30], [86.5, 86.5, 30], [86, 86, 30]] + [[86, 86, 30]] * 6  # phiên 3, 4 nằm sàn
        k, lai = mot_lenh(a, 1, self.TS)
        self.assertEqual(k, 5)
        self.assertAlmostEqual(lai, 0.86 * (1 - LUAT["phi"]["ban"]) / (1 + LUAT["phi"]["mua"]) - 1)

    def test_mo_cua_tran_thi_khong_mua(self):
        from quy.backtest import mot_lenh
        self.assertIsNone(mot_lenh([[100, 100, 30], [107, 107, 30]] + [[107, 107, 30]] * 9, 1, self.TS))

    def test_ket_luan(self):
        from quy.backtest import ket_luan
        tot, xau = dict(dot=8, chon=0.02, lai=0.02), dict(dot=6, chon=-0.01, lai=-0.01)
        self.assertIn("OVERFITTING", ket_luan(tot, xau))
        self.assertIn("UNDERFITTING", ket_luan(xau))
        self.assertIn("TẠM DÙNG", ket_luan(tot, tot))
        self.assertIn("ÍT DỮ LIỆU", ket_luan(dict(tot, dot=2), tot))

    def test_ty_trong_trong_khung(self):
        import random
        from quy.chiatien import CACH
        random.seed(1)
        r = {m: [random.gauss(0, s) for _ in range(250)] for m, s in zip("ABCDE", (0.01, 0.015, 0.02, 0.03, 0.05))}
        for f in CACH.values():
            w = f(r, 0.125, 0.25)
            self.assertAlmostEqual(sum(w.values()), 1, 6)
            self.assertTrue(all(0.125 - 1e-6 <= x <= 0.25 + 1e-6 for x in w.values()), w)


class LenhClaude(unittest.TestCase):
    """Phần đầu file lệnh hỏng thì cả nhóm gõ lệnh không chạy."""

    def test_phan_dau_doc_duoc(self):
        tep = sorted((GOC / ".claude" / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(tep), 15)
        for p in tep:
            dau = p.read_text(encoding="utf-8").split("---\n")[1].strip().split("\n")
            o = dict(x.split(": ", 1) for x in dau)
            self.assertEqual(o["name"], p.parent.name)
            for k in ("description", "argument-hint"):
                if k in o:
                    self.assertTrue(o[k].startswith('"') and o[k].endswith('"'), f"{p.parent.name}: {k} phải nằm trong ngoặc kép")
