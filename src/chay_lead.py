"""Chạy từ bất kỳ thư mục nào: python src/chay_lead.py [--baseline]."""
import argparse
import ast
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', action='store_true', help='Lưu mốc gốc một lần, không ghi đè')
    args = parser.parse_args()
    os.chdir(ROOT)
    dest = ROOT / 'ket-qua' / ('baseline' if args.baseline else 'hien-tai')
    if args.baseline and (dest / 'summary.json').exists():
        parser.error('Baseline đã tồn tại; dùng lệnh không có --baseline để chạy phiên bản hiện tại.')
    dest.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONIOENCODING='utf-8', MPLBACKEND='Agg')

    def run(name, *arguments):
        result = subprocess.run([sys.executable, *arguments], cwd=ROOT, env=env,
                                capture_output=True, text=True, encoding='utf-8')
        (dest / name).write_text(result.stdout + result.stderr, encoding='utf-8')
        if result.returncode:
            raise SystemExit(f'Lỗi: xem {dest / name}')
        print(result.stdout.strip())

    run('tests.txt', '-m', 'unittest', 'discover', '-s', 'tests')
    practice = dest / 'report_CAB-L01.csv'
    production = dest / 'report_CAB-B01.csv'
    run('checker_CAB-L01.txt', 'src/kiem_cabin.py', 'luyen/CAB-L01', '--out', str(practice))
    run('grader_CAB-L01.txt', 'src/cham_report.py', str(practice), 'luyen/dap_an_CAB-L01.csv')
    run('checker_CAB-B01.txt', 'src/kiem_cabin.py', 'lo/CAB-B01', '--out', str(production))
    source = ROOT / 'src/kiem_cabin.py'
    tree = ast.parse(source.read_text(encoding='utf-8'))
    pending = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith('todo'):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
                body = body[1:]
            if not body or all(isinstance(item, ast.Pass) for item in body):
                pending.append(node.name)
    rows = list(csv.DictReader(production.open(encoding='utf-8', newline='')))
    summary = {
        'script_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'pending_todos': pending,
        'CAB_B01_flags': len(rows),
        'by_part': dict(Counter(r['phan'] for r in rows)),
        'high_by_part': dict(Counter(r['phan'] for r in rows if r['muc'] == 'cao')),
        'note': 'Cờ chưa phải lỗi xác nhận. Chưa đủ điều kiện nộp nếu còn TODO hoặc thiếu kiểm tay.',
    }
    (dest / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f'Đã lưu tại {dest.relative_to(ROOT)}. Chưa tự ghi đè report nộp chính thức.')


if __name__ == '__main__':
    main()
