"""Ghép bằng chứng đã bàn giao, không tự xác nhận ảnh thay người kiểm."""
import csv
import json
import shutil
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kiem_cabin import nap_lo

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    with (ROOT / path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main():
    q = ROOT / 'ket-qua'
    archive = q / 'ca-nhan/2A202603269/issue_list_vinh.csv'
    if not archive.exists():
        shutil.copy2(q / 'issue_list.csv', archive)
    sources = ['ca-nhan/2A202603268/issue_list_nam.csv', 'ca-nhan/2A202603290/issue_list_dms_khoi.csv',
               'ca-nhan/2A202603219/issue_list_manh.csv', 'ca-nhan/2A202603269/issue_list_vinh.csv', 'ca-nhan/2A202603197/issue_list_dung.csv']
    rows = [r for source in sources for r in read('ket-qua/' + source)]
    cols = list(rows[0])
    extra = [
        ('I-DUNG-005', '3', 'ann=15;18', 'trung_ghe', 'loi_that',
         'Sửa seat person18 từ S5 thành S4; hai người ở hai ghế khác nhau, không xóa person',
         'Ảnh có người tại S5 và S4; box18 ở S4 nhưng thuộc tính ghi S5.'),
        ('I-DUNG-006', '9', 'ann=51', 'tre_ghe_lai', 'can_xac_nhan',
         'Giữ Hold ca này; người phụ trách xác minh age và bối cảnh S1, không tự đổi child thành adult từ hình vẽ',
         'Đã mở ảnh: person51 tại S1, age=child; hình mô phỏng không đủ kết luận tuổi thực.'),
        ('I-DUNG-007', '12', 'ann=85', 'thieu_thuoc_tinh', 'loi_that',
         'Bổ sung belt theo dây nhìn thấy sau rà soát; không sửa đầu vào lab',
         'JSON thiếu belt ở person85; ảnh thấy dây chéo và dây ngang cùng S2.'),
    ]
    evidence = q / 'issue/2A202603197'
    evidence.mkdir(parents=True, exist_ok=True)
    for issue, image, pos, rule, decision, action, note in extra:
        target = evidence / f'oms_{image}.png'
        if not target.exists():
            import xem
            xem.xem_oms(str(ROOT / 'lo/CAB-B01'), int(image))
            shutil.copy2(ROOT / f'xem_oms_{image}.png', target)
        values = [issue, 'oms', image, pos, target.relative_to(ROOT).as_posix(),
                  'Bài 1 · Day22-OMS; sơ đồ ghế CAB-B01', decision, action,
                  'Nguyễn Mạnh Dũng', rule, note + ' Lead đối chiếu ảnh mô phỏng bằng AI; chưa phải xác nhận trực tiếp của sinh viên.']
        rows.append(dict(zip(cols, values)))
    confirmations = q / 'ca-nhan/2A202603197/xac_nhan_dung.csv'
    if confirmations.exists():
        confirmed = {r['ma_issue']: r for r in read('ket-qua/ca-nhan/2A202603197/xac_nhan_dung.csv')}
        rows = [confirmed.get(r['ma_issue'], r) for r in rows]
    ids = [r['ma_issue'] for r in rows]
    if len(ids) != len(set(ids)):
        raise ValueError('Mã issue trùng')
    with (q / 'issue_list.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    report = read('ket-qua/hien-tai/report_CAB-B01.csv')
    key = lambda r: (r['phan'], r['doi_tuong'], r['vi_tri'], r.get('quy_tac', r.get('quy_tac_script')))
    covered = {key(r) for r in rows}
    missing = [r for r in report if r['phan'] == 'oms' and r['muc'] == 'cao' and key(r) not in covered]
    if missing:
        raise ValueError(f'Còn {len(missing)} cờ OMS cao thiếu issue')
    for r in rows:
        p = r['anh_cat_hoac_toa_do']
        if p.endswith('.png') and not (ROOT / p).is_file():
            raise ValueError('Thiếu ảnh: ' + p)
    shutil.copy2(q / 'hien-tai/report_CAB-B01.csv', q / 'report_CAB-B01.csv')
    L = nap_lo(str(ROOT / 'lo/CAB-B01'))
    audit = {'issues': len(rows), 'decisions': dict(Counter(r['quyet_dinh'] for r in rows)),
             'report_flags': len(report), 'covered_unique_flags': len({key(r) for r in report} & covered),
             'oms_high_uncovered': missing, 'manifest_rows': len(L['manifest']),
             'clips': len(L['frames']), 'frames': sum(map(len, L['frames'].values())),
             'images': len(L['coco']['images']), 'annotations': len(L['coco']['annotations']),
             'confirmed_issue_rows': len(confirmed) if confirmations.exists() else 0,
             'note': 'Xác nhận của Dũng lưu trong xac_nhan_dung.csv, theo ảnh đại diện/bảng đã trình bày; không xác nhận mọi frame video. Không cộng số issue thành precision đại diện toàn lô.'}
    (q / 'hien-tai/audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
