"""TODO-6: five deliberate errors, five valid cases and mask boundaries.

Run from the repository root: python -m unittest discover -s tests -v
"""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc


def person(ann_id=1, seat="S1", belt="fastened"):
    return {"id": ann_id, "category_id": 1,
            "attributes": {"seat": seat, "belt": belt}}


def belt(ann_id=2, seat="S1", part="diagonal", polygons=None):
    return {"id": ann_id, "category_id": 4,
            "attributes": {"seat": seat, "part": part},
            "segmentation": polygons if polygons is not None else [[10, 10, 19, 10, 19, 19, 10, 19]]}


def wrist(x="15", y="15", occluded="0", outside="0"):
    return dict(x=x, y=y, occluded=occluded, outside=outside)


def lot(annotations, pose=None):
    return {"ten_lop": {1: "person", 4: "seatbelt"},
            "coco": {"images": [{"id": 1, "width": 64, "height": 64}]},
            "anh": {1: annotations}, "pose": pose or {}}


# These ten cases are also the reproducible AI prompt experiment.
PROMPT_CASES = [
    ("SAI-1", lot([person()]), ["thieu_mat_na"]),
    ("SAI-2", lot([person(), belt(part="lap")]), ["thieu_mat_na"]),
    ("SAI-3", lot([person(), belt(seat="S2")]), ["thieu_mat_na"]),
    ("SAI-4", lot([person(), belt()], {1: {10: wrist()}}), ["mat_na_phu_tay"]),
    ("SAI-5", lot([person(), belt(), belt(3)]), ["mat_na_trung"]),
    ("DUNG-1", lot([person(), belt()], {1: {10: wrist("30", "30")}}), []),
    ("DUNG-2", lot([person(belt="unknown")]), []),
    ("DUNG-3", lot([person(belt="not_fastened")]), []),
    ("DUNG-4", lot([person(), belt()], {1: {10: wrist(occluded="1")}}), []),
    ("DUNG-5", lot([person(), belt()], {1: {11: wrist(outside="1")}}), []),
]


class SeatbeltTest(unittest.TestCase):
    def flags(self, data):
        original = copy.deepcopy(data)
        with patch.object(qc, "FLAGS", []):
            qc.todo6_bai2_mat_na(data)
            result = copy.deepcopy(qc.FLAGS)
        self.assertEqual(data, original, "QC must preserve input annotations")
        return result

    def test_five_errors_and_five_valid_cases(self):
        for name, data, expected in PROMPT_CASES:
            with self.subTest(case=name):
                flags = self.flags(data)
                self.assertEqual(sorted(f["quy_tac"] for f in flags), sorted(expected))
                for f in flags:
                    self.assertEqual((f["phan"], f["doi_tuong"], f["muc"], f["bai"]),
                                     ("oms", "1", "cao", "Bài 2"))
                    self.assertTrue(f["vi_tri"].startswith("ann="))
                    self.assertTrue(f["chi_tiet"])

    def test_overlap_uses_pixels_and_strict_thirty_percent(self):
        # Inclusive rasterization: each square has 100 pixels; overlap 30 or 40.
        for left, expected in ((17, []), (16, ["mat_na_trung"])):
            with self.subTest(left=left):
                other = belt(3, part="lap", polygons=[[left, 10, left + 9, 10, left + 9, 19, left, 19]])
                self.assertEqual([f["quy_tac"] for f in self.flags(lot([belt(), other]))], expected)

    def test_smaller_mask_area_is_denominator(self):
        small = belt(3, part="lap", polygons=[[12, 12, 14, 12, 14, 14, 12, 14]])
        self.assertEqual([f["quy_tac"] for f in self.flags(lot([belt(), small]))], ["mat_na_trung"])

    def test_multiple_polygons_are_united_and_wrists_grouped(self):
        mask = belt(polygons=[[10, 10, 19, 10, 19, 19, 10, 19],
                              [30, 30, 39, 30, 39, 39, 30, 39]])
        flags = self.flags(lot([person(), mask], {1: {10: wrist(), 11: wrist("35", "35")}}))
        self.assertEqual(len(flags), 1)
        self.assertEqual(flags[0]["quy_tac"], "mat_na_phu_tay")
        self.assertIn("10", flags[0]["chi_tiet"])
        self.assertIn("11", flags[0]["chi_tiet"])

    def test_lap_does_not_trigger_wrist_rule_and_blank_points_are_skipped(self):
        diagonal = belt(polygons=[[30, 30, 39, 30, 39, 39, 30, 39]])
        data = lot([person(), diagonal, belt(3, part="lap")],
                   {1: {10: wrist(), 11: wrist("", "")}})
        self.assertEqual(self.flags(data), [])

    def test_negative_wrist_does_not_wrap_to_last_pixel(self):
        mask = belt(polygons=[[60, 10, 63, 10, 63, 19, 60, 19]])
        self.assertEqual(self.flags(lot([person(), mask], {1: {10: wrist("-1", "15")}})), [])

    def test_masks_and_wrists_do_not_leak_between_images(self):
        data = lot([person()])
        data["coco"]["images"].append({"id": 2, "width": 64, "height": 64})
        data["anh"][2] = [belt()]
        data["pose"] = {1: {10: wrist()}}
        flags = self.flags(data)
        self.assertEqual([(f["doi_tuong"], f["quy_tac"]) for f in flags], [("1", "thieu_mat_na")])


if __name__ == "__main__":
    unittest.main()
