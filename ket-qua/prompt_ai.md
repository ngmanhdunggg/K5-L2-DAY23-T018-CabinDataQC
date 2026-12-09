# Tổng hợp quy tắc AI hỗ trợ — Day 23 · T018

Giữ hai phần thử nghiệm: TODO-1 kiểm phiếu đồng ý của Vũ Hoàng Nam và TODO-6 mặt nạ dây an toàn của Vũ Tiến Vinh.
Các số đo trước/sau trong từng phần là kết quả lịch sử tại thời điểm thành viên chạy thử, chưa phải số đo toàn script sau hợp nhất.
`ket-qua/report_CAB-B01.csv` được tạo lại bằng phiên bản code đã hợp nhất TODO-1–6.

## Quy tắc AI hỗ trợ — TODO-1 kiểm phiếu đồng ý

Phần của Vũ Hoàng Nam (2A202603268), nhóm T018. Tài liệu này ghi prompt yêu cầu triển khai theo guideline có sẵn và kết quả chạy thật trong phiên làm việc. Không chứa ảnh mặt/video; không coi kết quả AI là xác nhận của người học. Phần này lưu thử nghiệm TODO-1 của Nam; thử nghiệm TODO-6 của Vinh được giữ ở phần tiếp theo.

### Prompt theo 4 phần

> **1. Dữ liệu vào:** Viết `todo1_hoso_phieu(L)` trong `src/kiem_cabin.py`. `L['manifest']` chứa các dòng `hoso/manifest.csv`: `file`, `person_id`, `source`, `consent_id`. `L['phieu']` là dict theo `consent_id` từ `hoso/phieu_dong_y.csv`, gồm `person_id`, `muc_dich`, `du_lieu`, `thoi_han`, `rut_lai`, `lien_he`, `don_vi`, `nguoi_tick`, `trang_thai`. CSV dùng chuỗi `"1"`/`"0"`. Lô thật của bài dùng `source=real` hoặc `source=synth`.
>
> **2. Quy tắc:** Theo docstring TODO-1 và TEAM.md: chỉ `source=real` cần phiếu. Thiếu mã → `thieu_phieu`; mã không tồn tại → `phieu_khong_ton_tai`; phiếu không khớp `person_id` của file → `phieu_sai_nguoi`. Phiếu phải có đủ 6 ô bằng `"1"`, `nguoi_tick=nguoi_tham_gia`, `trang_thai` khác `da_rut`; vi phạm → `phieu_khong_hop_le`. Không cờ synthetic vì thiếu phiếu. Kiểm độc lập sai người và điều kiện phiếu nếu có đủ dữ liệu, nhưng không cờ tiếp khi phiếu không tồn tại.
>
> **3. Dữ liệu ra:** Dùng `flag('hoso', file, 'consent_id', ma_quy_tac, 'cao', 'Ô 2', chi_tiet)`. Ghi mã phiếu và cột vi phạm trong `chi_tiet`. Giữ 7 cột report chính thức. Không sửa dữ liệu đầu vào.
>
> **4. Ràng buộc:** Dùng thư viện chuẩn Python; không đọc ảnh/video, không gọi API, không tự suy đoán guideline; từng nhánh kiểm tra ngắn dưới 15 dòng (hàm tổng có nhiều nhánh). Thay lời gọi `hoso_thieu_phieu_co_ban` trong `main()` bằng TODO-1, tránh cờ synthetic sai và cờ trùng. Kèm 5 ca sai cố ý và 5 ca đúng; kỳ vọng mỗi ca sai phát 1 cờ, mỗi ca đúng phát 0 cờ.

### Fixture và 5 ca sai cố ý

Fixture mặc định: file `clip.mp4`, `person_id=P1`, `source=real`, `consent_id=C1`; phiếu C1 của P1, đủ 6 ô `1`, người tham gia tự tick, trạng thái `hieu_luc`. Mỗi ca là một bản sao riêng, chỉ thay đổi trường mô tả.

| Ca | Thay đổi | Kỳ vọng | Thực tế |
| --- | --- | --- | --- |
| missing | consent_id trống | 1 `thieu_phieu` | PASS, 1 cờ |
| unknown | consent_id=C404 không có trong bảng phiếu | 1 `phieu_khong_ton_tai` | PASS, 1 cờ |
| wrong_person | Phiếu C1 có person_id=P2 | 1 `phieu_sai_nguoi` | PASS, 1 cờ |
| withdrawn | Phiếu C1 có trang_thai=da_rut | 1 `phieu_khong_hop_le` | PASS, 1 cờ |
| unchecked | Phiếu C1 có lien_he=0 | 1 `phieu_khong_hop_le` | PASS, 1 cờ |

### 5 ca đúng

| Ca | Dữ liệu | Kỳ vọng | Thực tế |
| --- | --- | --- | --- |
| valid_real | Fixture hợp lệ | 0 cờ | PASS, 0 cờ |
| synth_no_consent | source=synth, consent_id trống | 0 cờ | PASS, 0 cờ |
| synthetic_no_consent | source=synthetic, consent_id trống | 0 cờ | PASS, 0 cờ |
| not_withdrawn | Phiếu hieu_luc, ngay_rut trống | 0 cờ | PASS, 0 cờ |
| shared_valid_consent | Hai file cùng P1 dùng phiếu C1 hợp lệ | 0 cờ | PASS, 0 cờ |

Tổng: **5/5 cờ ở bộ sai; 0 cờ ở bộ đúng; 10/10 ca PASS**. Fixture/test nằm trong `tests/test_hoso.py`; kết quả tái tạo tại `ket-qua/ca-nhan/2A202603268/thu_prompt_nam.csv`. Các test bổ sung kiểm riêng từng ô tick, `nguoi_tick=nhan_vien`, train/test leakage, train/val hợp lệ, ô 0 clip và ô bằng mục tiêu.

### Code đã thay đổi và giới hạn

- Thay `pass` của TODO-1/2 bằng kiểm theo schema và mã trong `docs/ma-quy-tac.md`.
- Bỏ lời gọi checker thiếu phiếu cơ bản vì nó cờ cả synthetic; giữ định nghĩa để đối chiếu starter.
- TODO-2 nhận `synth` (giá trị thực tế) và `synthetic`, chỉ đếm `real`, duyệt đủ tích Descartes `hang × cot`, báo leakage một lần theo người.
- Đây là triển khai AI hỗ trợ trong phiên hiện tại, không có vòng sửa code AI riêng được người học thực hiện. Không ghi nhận giả một lần Nam tự sửa code. Nam cần đọc, chạy lại và bổ sung điều mình thực sự chỉnh trước khi nộp.

### Kết quả CAB-L01

| Phạm vi | Trước | Sau |
| --- | --- | --- |
| Tổng cờ | 30 | 25 |
| Precision bắt buộc toàn script | 26,7% | 94,1% |
| Recall bắt buộc toàn script | 30,8% | 61,5% |
| Lỗi bắt buộc riêng biệt bắt được | 8/26 | 16/26 |

Riêng TODO-1/2 sau sửa: 17 cờ tương ứng 9 lỗi riêng biệt, 8 cờ trùng do nhiều file dùng chung phiếu, 0 cờ nhầm; precision/recall **100% trên 9 lỗi thuộc phạm vi này**. Không lấy điểm chấm trên tập con làm điểm toàn bài. CAB-L01 không bao phủ hết mọi loại lỗi phiếu; test giả lập bổ sung sai người/mã không tồn tại/người tick hộ.

Ở bản chạy riêng của Nam trước khi hợp nhất, toàn script còn thiếu recall ≥80% vì TODO-3–7 chưa triển khai; checker danh tính cơ bản vẫn cờ nhầm ghi chú “GPS tắt”. Không có đáp án CAB-B01 nên không suy ra precision/recall lô chấm.

### Chạy lại bằng CMD

```bat
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe -X utf8 src\kiem_cabin.py luyen\CAB-L01 --out ket-qua\report_CAB-L01_sau_nam.csv
.venv\Scripts\python.exe -X utf8 src\cham_report.py ket-qua\report_CAB-L01_sau_nam.csv luyen\dap_an_CAB-L01.csv
.venv\Scripts\python.exe -X utf8 src\kiem_cabin.py lo\CAB-B01 --out ket-qua\report_CAB-B01.csv
.venv\Scripts\python.exe -X utf8 src\ban_giao_nam.py
```

## Quy tắc AI hỗ trợ — TODO-6 mặt nạ dây an toàn

Người phụ trách: Vũ Tiến Vinh — 2A202603269. Công cụ: Codex trong workspace.
Đây là phần thử nghiệm bàn giao cho Vũ Hoàng Nam tổng hợp theo TEAM.md.

### Prompt triển khai

1. **Dữ liệu vào:** `oms/instances_default.json` có images(id,width,height), annotations(id,image_id,category_id,segmentation,attributes). Category `person` có seat/belt; `seatbelt` có seat/part. Segmentation là danh sách polygon COCO, tọa độ pixel ảnh gốc. `oms/pose_points.csv` nối với person bằng `person_ann_id`, điểm cổ tay 10/11, cột x,y,occluded,outside. Dùng cấu trúc L đã nạp trong `nap_lo()`.
2. **Quy tắc:** bám docstring TODO-6 và Bài 2 Day22 trong đề Day23. Person belt=fastened nhưng không có mặt nạ diagonal cùng seat trong cùng ảnh thì gắn `thieu_mat_na`. Cổ tay Visible (occluded=0, outside=0, có tọa độ) nằm trong mặt nạ diagonal thì gắn `mat_na_phu_tay`. Hai mặt nạ seatbelt giao nhau >30% diện tích mặt nạ nhỏ hơn thì gắn `mat_na_trung`. Hợp tất cả polygon của mỗi annotation trước khi so. Không dùng bbox/area metadata thay mặt nạ pixel.
3. **Đầu ra:** thêm qua `flag()` các cột phan=oms, doi_tuong=image_id, vi_tri=ann=<id>[;<id>...], quy_tac đúng bảng mã, muc=cao, bai=Bài 2; chi_tiet gồm seat, ID/điểm/tọa độ hoặc số pixel giao để người kiểm mở ảnh. Mỗi cặp mask chỉ báo một lần, gộp các cổ tay trúng cùng mask.
4. **Ràng buộc:** chỉ sửa hàm `todo6_bai2_mat_na`, giữ nguyên dữ liệu và hàm chung; không đọc ảnh/video trong checker, lấy kích thước từ COCO. Dùng Pillow và NumPy theo gợi ý TODO-6 và requirements.txt. Không coi can_review=true ở trẻ là lỗi. Không dùng vị trí ghế nhớ từ Day22. Không suy ra cờ tự động là lỗi đã được người học xác nhận. Ràng buộc thư viện chuẩn/<15 dòng trong mẫu minh họa không được áp cho toàn bộ TODO-6 vì đề này yêu cầu phép toán mặt nạ Pillow/NumPy.

### 5 ca sai cố ý và 5 ca đúng

Các ca ở `PROMPT_CASES` trong `tests/test_todo6.py`; ảnh giả lập 64×64 chỉ có schema/toạ độ, không có ảnh mặt. Mỗi ca chạy độc lập, xóa FLAGS giữa các ca.

| Ca | Dữ liệu thử | Kỳ vọng | Thực tế |
|---|---|---|---|
| SAI-1 | Person fastened, không mask | 1 thieu_mat_na | 1 thieu_mat_na |
| SAI-2 | Person fastened, chỉ có lap cùng ghế | 1 thieu_mat_na | 1 thieu_mat_na |
| SAI-3 | Person S1 fastened, diagonal thuộc S2 | 1 thieu_mat_na | 1 thieu_mat_na |
| SAI-4 | Cổ tay 10 Visible (15,15) trong diagonal | 1 mat_na_phu_tay | 1 mat_na_phu_tay |
| SAI-5 | Hai mask riêng ID nhưng cùng polygon | 1 mat_na_trung | 1 mat_na_trung |
| DUNG-1 | Fastened có diagonal, cổ tay (30,30) ngoài mask | 0 | 0 |
| DUNG-2 | Belt unknown, không mask | 0 | 0 |
| DUNG-3 | Belt not_fastened, không mask | 0 | 0 |
| DUNG-4 | Cổ tay trong mask nhưng occluded=1 | 0 | 0 |
| DUNG-5 | Cổ tay trong mask nhưng outside=1 | 0 | 0 |

Kết quả: bộ SAI có đủ **5/5 cờ**, bộ ĐÚNG có **0/5 cờ**. Chi tiết máy đọc được: `ket-qua/ca-nhan/2A202603269/thu_prompt.json`.

Lệnh: `python -m unittest discover -s tests -p test_todo6.py -v`.
Thử bổ sung: đúng 30% không cờ, 40% có cờ, mẫu số là mask nhỏ hơn; union đa polygon; cổ tay âm/thiếu tọa độ; không trộn ảnh; lap không chịu quy tắc phủ cổ tay.

### Các bước chỉnh và giới hạn sau thử

- Trước triển khai, hàm còn `pass`: cả 5 ca sai không tạo cờ; lưu ý này mô tả baseline thật, không phải một phiên bản AI từng sinh lỗi khác.
- Bản triển khai dùng raster polygon thay vì bbox; Visible cần cả hai trạng thái bằng 0. Kiểm biên tọa độ trước khi truy cập NumPy để tọa độ âm không trỏ sang cuối ảnh. Dùng so nguyên `overlap*10 > smaller*3` cho ngưỡng nghiêm ngặt.
- Bộ thử không phát hiện lỗi cần sửa tiếp trong hàm sau triển khai; không tự khai một vòng sửa AI không xảy ra. Ảnh minh chứng được chỉnh ROI và tách chú thích sau khi thấy crop đầu của image 19 chưa chứa vùng lỗi; việc đó không đổi thuật toán hoặc dữ liệu nhãn.
- Trên CAB-L01: riêng TODO-6 tạo 4 cờ, khớp 2/2 lỗi TODO-6 trong đáp án, 2 cờ không khớp loại lỗi (precision 50%, recall 100%). Image 3 cần sửa seat; image 13 cần xem belt do thân bị che. Giữ kết quả này, không bỏ quy tắc để tăng điểm trên đáp án luyện.
- Trên CAB-B01 không có đáp án: 5 cờ là yêu cầu xem ảnh, không phải precision/recall đã biết. Kết quả đối chiếu ảnh ban đầu sau bàn giao, Nguyễn Mạnh Dũng đã xem và xác nhận cả 5 ca VINH-001–005 trong chat. Xem ket-qua/ca-nhan/2A202603197/xac_nhan_dung.csv; không ghi nhận thay Vinh/Nam đã xác nhận.
