# Quy tắc AI hỗ trợ — TODO-1 kiểm phiếu đồng ý

Phần của Vũ Hoàng Nam (2A202603268), nhóm T018. Tài liệu này ghi prompt yêu cầu triển khai theo guideline có sẵn và kết quả chạy thật trong phiên làm việc. Không chứa ảnh mặt/video; không coi kết quả AI là xác nhận của người học. Các thử nghiệm TODO-3–7 của thành viên khác chưa có để tổng hợp.

## Prompt theo 4 phần

> **1. Dữ liệu vào:** Viết `todo1_hoso_phieu(L)` trong `src/kiem_cabin.py`. `L['manifest']` chứa các dòng `hoso/manifest.csv`: `file`, `person_id`, `source`, `consent_id`. `L['phieu']` là dict theo `consent_id` từ `hoso/phieu_dong_y.csv`, gồm `person_id`, `muc_dich`, `du_lieu`, `thoi_han`, `rut_lai`, `lien_he`, `don_vi`, `nguoi_tick`, `trang_thai`. CSV dùng chuỗi `"1"`/`"0"`. Lô thật của bài dùng `source=real` hoặc `source=synth`.
>
> **2. Quy tắc:** Theo docstring TODO-1 và TEAM.md: chỉ `source=real` cần phiếu. Thiếu mã → `thieu_phieu`; mã không tồn tại → `phieu_khong_ton_tai`; phiếu không khớp `person_id` của file → `phieu_sai_nguoi`. Phiếu phải có đủ 6 ô bằng `"1"`, `nguoi_tick=nguoi_tham_gia`, `trang_thai` khác `da_rut`; vi phạm → `phieu_khong_hop_le`. Không cờ synthetic vì thiếu phiếu. Kiểm độc lập sai người và điều kiện phiếu nếu có đủ dữ liệu, nhưng không cờ tiếp khi phiếu không tồn tại.
>
> **3. Dữ liệu ra:** Dùng `flag('hoso', file, 'consent_id', ma_quy_tac, 'cao', 'Ô 2', chi_tiet)`. Ghi mã phiếu và cột vi phạm trong `chi_tiet`. Giữ 7 cột report chính thức. Không sửa dữ liệu đầu vào.
>
> **4. Ràng buộc:** Dùng thư viện chuẩn Python; không đọc ảnh/video, không gọi API, không tự suy đoán guideline; từng nhánh kiểm tra ngắn dưới 15 dòng (hàm tổng có nhiều nhánh). Thay lời gọi `hoso_thieu_phieu_co_ban` trong `main()` bằng TODO-1, tránh cờ synthetic sai và cờ trùng. Kèm 5 ca sai cố ý và 5 ca đúng; kỳ vọng mỗi ca sai phát 1 cờ, mỗi ca đúng phát 0 cờ.

## Fixture và 5 ca sai cố ý

Fixture mặc định: file `clip.mp4`, `person_id=P1`, `source=real`, `consent_id=C1`; phiếu C1 của P1, đủ 6 ô `1`, người tham gia tự tick, trạng thái `hieu_luc`. Mỗi ca là một bản sao riêng, chỉ thay đổi trường mô tả.

| Ca | Thay đổi | Kỳ vọng | Thực tế |
| --- | --- | --- | --- |
| missing | consent_id trống | 1 `thieu_phieu` | PASS, 1 cờ |
| unknown | consent_id=C404 không có trong bảng phiếu | 1 `phieu_khong_ton_tai` | PASS, 1 cờ |
| wrong_person | Phiếu C1 có person_id=P2 | 1 `phieu_sai_nguoi` | PASS, 1 cờ |
| withdrawn | Phiếu C1 có trang_thai=da_rut | 1 `phieu_khong_hop_le` | PASS, 1 cờ |
| unchecked | Phiếu C1 có lien_he=0 | 1 `phieu_khong_hop_le` | PASS, 1 cờ |

## 5 ca đúng

| Ca | Dữ liệu | Kỳ vọng | Thực tế |
| --- | --- | --- | --- |
| valid_real | Fixture hợp lệ | 0 cờ | PASS, 0 cờ |
| synth_no_consent | source=synth, consent_id trống | 0 cờ | PASS, 0 cờ |
| synthetic_no_consent | source=synthetic, consent_id trống | 0 cờ | PASS, 0 cờ |
| not_withdrawn | Phiếu hieu_luc, ngay_rut trống | 0 cờ | PASS, 0 cờ |
| shared_valid_consent | Hai file cùng P1 dùng phiếu C1 hợp lệ | 0 cờ | PASS, 0 cờ |

Tổng: **5/5 cờ ở bộ sai; 0 cờ ở bộ đúng; 10/10 ca PASS**. Fixture/test nằm trong `tests/test_hoso.py`; kết quả tái tạo tại `ket-qua/thu_prompt_nam.csv`. Các test bổ sung kiểm riêng từng ô tick, `nguoi_tick=nhan_vien`, train/test leakage, train/val hợp lệ, ô 0 clip và ô bằng mục tiêu.

## Code đã thay đổi và giới hạn

- Thay `pass` của TODO-1/2 bằng kiểm theo schema và mã trong `docs/ma-quy-tac.md`.
- Bỏ lời gọi checker thiếu phiếu cơ bản vì nó cờ cả synthetic; giữ định nghĩa để đối chiếu starter.
- TODO-2 nhận `synth` (giá trị thực tế) và `synthetic`, chỉ đếm `real`, duyệt đủ tích Descartes `hang × cot`, báo leakage một lần theo người.
- Đây là triển khai AI hỗ trợ trong phiên hiện tại, không có vòng sửa code AI riêng được người học thực hiện. Không ghi nhận giả một lần Nam tự sửa code. Nam cần đọc, chạy lại và bổ sung điều mình thực sự chỉnh trước khi nộp.

## Kết quả CAB-L01

| Phạm vi | Trước | Sau |
| --- | --- | --- |
| Tổng cờ | 30 | 25 |
| Precision bắt buộc toàn script | 26,7% | 94,1% |
| Recall bắt buộc toàn script | 30,8% | 61,5% |
| Lỗi bắt buộc riêng biệt bắt được | 8/26 | 16/26 |

Riêng TODO-1/2 sau sửa: 17 cờ tương ứng 9 lỗi riêng biệt, 8 cờ trùng do nhiều file dùng chung phiếu, 0 cờ nhầm; precision/recall **100% trên 9 lỗi thuộc phạm vi này**. Không lấy điểm chấm trên tập con làm điểm toàn bài. CAB-L01 không bao phủ hết mọi loại lỗi phiếu; test giả lập bổ sung sai người/mã không tồn tại/người tick hộ.

Toàn script còn thiếu recall ≥80% vì TODO-3–7 chưa triển khai; checker danh tính cơ bản vẫn cờ nhầm ghi chú “GPS tắt”. Không có đáp án CAB-B01 nên không suy ra precision/recall lô chấm.

## Chạy lại bằng CMD

```bat
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe -X utf8 src\kiem_cabin.py luyen\CAB-L01 --out ket-qua\report_CAB-L01_sau_nam.csv
.venv\Scripts\python.exe -X utf8 src\cham_report.py ket-qua\report_CAB-L01_sau_nam.csv luyen\dap_an_CAB-L01.csv
.venv\Scripts\python.exe -X utf8 src\kiem_cabin.py lo\CAB-B01 --out ket-qua\report_CAB-B01.csv
.venv\Scripts\python.exe -X utf8 src\ban_giao_nam.py
```
