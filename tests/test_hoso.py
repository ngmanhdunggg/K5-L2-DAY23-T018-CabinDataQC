"""Behavior tests and reproducible five-bad/five-good consent experiment."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc

TICKS = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")


def consent_case():
    return {"manifest": [{"file": "clip.mp4", "source": "real", "person_id": "P1", "consent_id": "C1"}],
            "phieu": {"C1": {"person_id": "P1", **dict.fromkeys(TICKS, "1"),
                               "nguoi_tick": "nguoi_tham_gia", "trang_thai": "hieu_luc"}}}


def prompt_cases():
    bad = []
    for name, mutate, rule in [
        ("missing", lambda l: l["manifest"][0].update(consent_id=""), "thieu_phieu"),
        ("unknown", lambda l: l["manifest"][0].update(consent_id="C404"), "phieu_khong_ton_tai"),
        ("wrong_person", lambda l: l["phieu"]["C1"].update(person_id="P2"), "phieu_sai_nguoi"),
        ("withdrawn", lambda l: l["phieu"]["C1"].update(trang_thai="da_rut"), "phieu_khong_hop_le"),
        ("unchecked", lambda l: l["phieu"]["C1"].update(lien_he="0"), "phieu_khong_hop_le"),
    ]:
        lot = consent_case()
        mutate(lot)
        bad.append((name, lot, [rule]))
    good = [("valid_real", consent_case(), [])]
    for source in ("synth", "synthetic"):
        lot = consent_case()
        lot["manifest"][0].update(source=source, consent_id="")
        good.append((source + "_no_consent", lot, []))
    lot = consent_case()
    lot["phieu"]["C1"]["ngay_rut"] = ""
    good.append(("not_withdrawn", lot, []))
    lot = consent_case()
    lot["manifest"].append({**lot["manifest"][0], "file": "clip2.mp4"})
    good.append(("shared_valid_consent", lot, []))
    return bad + good


class ConsentTest(unittest.TestCase):
    def setUp(self):
        qc.FLAGS.clear()

    def test_five_bad_five_good(self):
        for name, lot, expected in prompt_cases():
            with self.subTest(name=name):
                qc.FLAGS.clear()
                qc.todo1_hoso_phieu(lot)
                self.assertEqual([f["quy_tac"] for f in qc.FLAGS], expected)

    def test_each_tick_and_staff_tick_are_invalid(self):
        for field in (*TICKS, "nguoi_tick"):
            with self.subTest(field=field):
                qc.FLAGS.clear()
                lot = consent_case()
                lot["phieu"]["C1"][field] = "nhan_vien" if field == "nguoi_tick" else "0"
                qc.todo1_hoso_phieu(lot)
                self.assertEqual([f["quy_tac"] for f in qc.FLAGS], ["phieu_khong_hop_le"])
                self.assertIn(field, qc.FLAGS[0]["chi_tiet"])


class SplitMatrixTest(unittest.TestCase):
    def setUp(self):
        qc.FLAGS.clear()

    def lot(self):
        return {"manifest": [
            {"file": "a", "source": "real", "person_id": "P1", "light": "ngay"},
            {"file": "b", "source": "real", "person_id": "P1", "light": "ngay"},
            {"file": "c", "source": "synth", "person_id": "S1", "light": "ham"}],
            "nguoi": {"P1": {"phu_kien": "kinh"}, "S1": {"phu_kien": "kinh"}},
            "chia_tap": {"a": "train", "b": "test", "c": "test"},
            "muc_tieu": {"hang": ["kinh"], "cot": ["ngay", "ham"], "muc_tieu_moi_o": 2}}

    def test_synth_test_leakage_and_zero_cell(self):
        lot = self.lot()
        before = copy.deepcopy(lot)
        qc.todo2_hoso_chia_tap_ma_tran(lot)
        self.assertCountEqual([(f["doi_tuong"], f["vi_tri"], f["quy_tac"]) for f in qc.FLAGS],
                              [("c", "split", "synth_trong_test"), ("P1", "split", "ro_ri_nguoi"),
                               ("ma_tran", "kinh|ham", "o_thieu")])
        self.assertEqual(lot, before)

    def test_train_val_is_allowed_and_leakage_is_once_per_person(self):
        lot = self.lot()
        lot["chia_tap"].update(b="val", c="train")
        qc.todo2_hoso_chia_tap_ma_tran(lot)
        self.assertEqual([f["quy_tac"] for f in qc.FLAGS], ["o_thieu"])
        qc.FLAGS.clear()
        lot["chia_tap"]["b"] = "test"
        lot["manifest"].append({**lot["manifest"][0], "file": "d"})
        lot["chia_tap"]["d"] = "test"
        qc.todo2_hoso_chia_tap_ma_tran(lot)
        self.assertEqual(sum(f["quy_tac"] == "ro_ri_nguoi" for f in qc.FLAGS), 1)


if __name__ == "__main__":
    unittest.main()
