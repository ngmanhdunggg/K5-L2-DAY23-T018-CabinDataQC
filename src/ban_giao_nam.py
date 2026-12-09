r"""Tái tạo bằng chứng hồ sơ của Nam; không thay cho kiểm chéo của người học.

Chạy từ gốc repo: .venv\Scripts\python.exe -X utf8 src\ban_giao_nam.py
Chạy checker chính trước để cập nhật report_CAB-B01.csv và report_CAB-L01_sau_nam.csv.
"""
import contextlib
import csv
import io
import json
import sys
from collections import Counter
from pathlib import Path

import cham_report as grade
import kiem_cabin as qc

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua/ca-nhan/2A202603268"
RULES = {"thieu_phieu", "phieu_khong_ton_tai", "phieu_sai_nguoi", "phieu_khong_hop_le",
         "synth_trong_test", "ro_ri_nguoi", "o_thieu"}


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows, fields=None):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    base = ROOT / "lo/CAB-B01/hoso"
    manifest = read(base / "manifest.csv")
    by_file = {r["file"]: r for r in manifest}
    people = {r["person_id"]: r for r in read(base / "nguoi_tham_gia.csv")}
    consents = {r["consent_id"]: r for r in read(base / "phieu_dong_y.csv")}
    splits = {r["file"]: r["split"] for r in read(base / "chia_tap.csv")}
    target = json.loads((base / "muc_tieu.json").read_text(encoding="utf-8"))
    cells = []
    for accessory in target["hang"]:
        for light in target["cot"]:
            files = [r["file"] for r in manifest if r["source"] == "real"
                     and people[r["person_id"]]["phu_kien"] == accessory and r["light"] == light]
            cells.append(dict(phu_kien=accessory, light=light, so_clip_real=len(files),
                              muc_tieu=target["muc_tieu_moi_o"],
                              thieu=max(0, target["muc_tieu_moi_o"] - len(files)),
                              files=";".join(files)))
    write(OUT / "ma_tran_CAB-B01_nam.csv", cells)
    matrix = {f"{r['phu_kien']}|{r['light']}": r for r in cells}
    report = read(ROOT / "ket-qua/report_CAB-B01.csv")
    issues = []
    for flag in report:
        rule, obj = flag["quy_tac"], flag["doi_tuong"]
        if rule not in RULES:
            continue
        if rule.startswith("phieu_") or rule == "thieu_phieu":
            row = by_file[obj]
            cid = row["consent_id"]
            p = consents.get(cid)
            evidence = f"lo/CAB-B01/hoso/manifest.csv file={obj}: source={row['source']}, person_id={row['person_id']}, consent_id={cid or '(trống)'}"
            if rule == "thieu_phieu":
                assert row["source"] == "real" and not cid
                action = "Hold clip; bổ sung phiếu hợp lệ trước khi dùng."
            elif rule == "phieu_khong_ton_tai":
                assert row["source"] == "real" and cid not in consents
                action = "Hold clip; xác minh mã phiếu và bổ sung hồ sơ."
            elif rule == "phieu_sai_nguoi":
                assert row["source"] == "real" and p["person_id"] != row["person_id"]
                evidence += f"; phieu_dong_y.csv consent_id={cid}: person_id={p['person_id']}"
                action = "Hold clip; xác minh người tham gia và liên kết đúng phiếu, không đổi mã theo phỏng đoán."
            else:
                problems = [f"{key}={p[key]}" for key in ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi") if p[key] != "1"]
                if p["nguoi_tick"] != "nguoi_tham_gia":
                    problems.append("nguoi_tick=" + p["nguoi_tick"])
                if p["trang_thai"] == "da_rut":
                    problems.append("trang_thai=da_rut; ngay_rut=" + p["ngay_rut"])
                assert row["source"] == "real" and problems
                evidence += f"; phieu_dong_y.csv consent_id={cid}: " + "; ".join(problems)
                action = ("Ngừng sử dụng các clip theo phiếu đã rút; xử lý theo quy trình rút đồng ý."
                          if p["trang_thai"] == "da_rut" else
                          "Hold các clip liên quan; lấy đồng ý đủ mục do chính người tham gia tick, không tự tick thay.")
            clause = "Ô 2 · Day23 · source=real cần phiếu đúng người, đủ 6 ô, tự tick, chưa rút"
        elif rule == "synth_trong_test":
            row = by_file[obj]
            assert row["source"] == "synth" and splits[obj] == "test"
            evidence = f"lo/CAB-B01/hoso/manifest.csv file={obj}: source=synth; chia_tap.csv file={obj}: split=test"
            action = "Loại synthetic khỏi test; phân chia lại theo quy định và chạy lại QC."
            clause = "Ô 3 · Day23 · synthetic không nằm trong test"
        elif rule == "ro_ri_nguoi":
            rows = [r for r in manifest if r["person_id"] == obj]
            assert {"train", "test"} <= {splits[r["file"]] for r in rows}
            evidence = f"lo/CAB-B01/hoso/manifest.csv person_id={obj}, cột file/person_id; chia_tap.csv cột split: " + "; ".join(f"{r['file']}={splits[r['file']]}" for r in rows)
            action = "Gom toàn bộ clip cùng person_id về một tập; chia lại và kiểm leakage."
            clause = "Ô 1 · Day23 · không trùng người giữa train và test"
        else:
            cell = matrix[flag["vi_tri"]]
            assert cell["thieu"] > 0
            evidence = (f"lo/CAB-B01/hoso/manifest.csv source=real/light; nguoi_tham_gia.csv person_id/phu_kien; "
                        f"muc_tieu.json muc_tieu_moi_o={cell['muc_tieu']}; ô={flag['vi_tri']}, đếm={cell['so_clip_real']}; "
                        "ket-qua/ca-nhan/2A202603268/ma_tran_CAB-B01_nam.csv cột files chứa toàn bộ khóa dòng")
            action = f"Bổ sung ít nhất {cell['thieu']} clip real đúng ô và hồ sơ hợp lệ; không bù bằng synthetic."
            clause = "Ô 1 · Day23 · ma trận chỉ đếm clip thật theo phụ kiện × ánh sáng"
        issues.append(dict(ma_issue=f"NAM-{len(issues)+1:03d}", phan="hoso", doi_tuong=obj,
                           vi_tri=flag["vi_tri"], anh_cat_hoac_toa_do=evidence,
                           bai_phien_ban_dieu_khoan=clause, quyet_dinh="loi_that", viec_can_lam=action,
                           nguoi_xu_ly="Vũ Hoàng Nam", quy_tac_script=rule,
                           ghi_chu="AI đối chiếu bảng nguồn; Nam cần đọc xác nhận; Lê Văn Khởi chưa kiểm chéo. Không sửa dữ liệu đầu vào."))
    fields = list(read(ROOT / "mau/issue_list.csv")[0])
    write(OUT / "issue_list_nam.csv", issues, fields)
    # Chỉ khởi tạo danh sách nhóm nếu chưa tồn tại; không ghi đè issue của thành viên khác.
    if not (OUT / "issue_list.csv").exists():
        write(OUT / "issue_list.csv", issues, fields)

    samples = []
    for source in ("real", "synth"):
        chosen = []
        for r in manifest:
            if r["source"] != source:
                continue
            p = consents.get(r["consent_id"])
            valid = source == "synth" or (p and p["person_id"] == r["person_id"]
                and all(p[k] == "1" for k in ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi"))
                and p["nguoi_tick"] == "nguoi_tham_gia" and p["trang_thai"] != "da_rut")
            if valid and not any(f["doi_tuong"] == r["file"] and f["quy_tac"] in RULES for f in report):
                chosen.append(r)
            if len(chosen) == (3 if source == "real" else 2):
                break
        for r in chosen:
            samples.append(dict(file=r["file"], source=source, person_id=r["person_id"], consent_id=r["consent_id"],
                                split=splits[r["file"]], ket_luan="hợp lệ trong phạm vi kiểm phiếu/chia tập theo file",
                                bang_chung=f"manifest.csv file={r['file']}; phieu_dong_y.csv consent_id={r['consent_id'] or '(không cần cho synth)'}; chia_tap.csv file={r['file']}",
                                ghi_chu="AI đối chiếu; chưa xác nhận nhãn DMS/OMS hoặc toàn bộ chất lượng clip"))
    write(OUT / "mau_hop_le_ngoai_co_nam.csv", samples)

    sys.path.insert(0, str(ROOT / "tests"))
    from test_hoso import prompt_cases
    trials = []
    for name, lot, expected in prompt_cases():
        qc.FLAGS.clear()
        qc.todo1_hoso_phieu(lot)
        actual = [f["quy_tac"] for f in qc.FLAGS]
        assert actual == expected, name
        trials.append(dict(ca=name, ky_vong=";".join(expected) or "0 cờ", thuc_te=";".join(actual) or "0 cờ",
                           so_co=len(actual), ket_qua="PASS"))
    write(OUT / "thu_prompt_nam.csv", trials)

    log = io.StringIO()
    truth = read(ROOT / "luyen/dap_an_CAB-L01.csv")
    for title, filename in (("TRƯỚC TODO-1/2", "report_CAB-L01_truoc_nam.csv"),
                            ("SAU TODO-1/2", "report_CAB-L01_sau_nam.csv")):
        rows = read(OUT / filename)
        with contextlib.redirect_stdout(log):
            print(title)
            grade.in_ket_qua(rows, truth)
            print()
    scoped_truth = [r for r in truth if r["phan"] == "hoso" and r["loai"] in
                    {"thieu_phieu", "synth_khong_phieu", "phieu_khong_ton_tai", "phieu_sai_nguoi",
                     "phieu_da_rut", "phieu_thieu_muc", "tick_san", "synth_trong_test", "ro_ri_nguoi", "o_thieu"}]
    with contextlib.redirect_stdout(log):
        print("RIÊNG TODO-1/2 — không đại diện điểm toàn bài")
        grade.in_ket_qua([r for r in read(OUT / "report_CAB-L01_sau_nam.csv") if r["quy_tac"] in RULES], scoped_truth)
    (OUT / "ket_qua_luyen_nam.txt").write_text(log.getvalue(), encoding="utf-8")
    print(f"{len(issues)} issue hồ sơ; {len(cells)} ô ma trận; {len(samples)} mẫu ngoài cờ; {len(trials)} ca prompt PASS.")
    print("Nguồn:", Counter(r["source"] for r in manifest))
    print("Cờ theo quy tắc:", Counter(r["quy_tac_script"] for r in issues))


if __name__ == "__main__":
    main()
