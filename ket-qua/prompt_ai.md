# Quy tắc AI hỗ trợ — TODO-6 mặt nạ dây an toàn

Người phụ trách: Vũ Tiến Vinh — 2A202603269. Công cụ: Codex trong workspace.
Đây là phần thử nghiệm bàn giao cho Vũ Hoàng Nam tổng hợp theo TEAM.md.

## Prompt triển khai

1. **Dữ liệu vào:** `oms/instances_default.json` có images(id,width,height), annotations(id,image_id,category_id,segmentation,attributes). Category `person` có seat/belt; `seatbelt` có seat/part. Segmentation là danh sách polygon COCO, tọa độ pixel ảnh gốc. `oms/pose_points.csv` nối với person bằng `person_ann_id`, điểm cổ tay 10/11, cột x,y,occluded,outside. Dùng cấu trúc L đã nạp trong `nap_lo()`.
2. **Quy tắc:** bám docstring TODO-6 và Bài 2 Day22 trong đề Day23. Person belt=fastened nhưng không có mặt nạ diagonal cùng seat trong cùng ảnh thì gắn `thieu_mat_na`. Cổ tay Visible (occluded=0, outside=0, có tọa độ) nằm trong mặt nạ diagonal thì gắn `mat_na_phu_tay`. Hai mặt nạ seatbelt giao nhau >30% diện tích mặt nạ nhỏ hơn thì gắn `mat_na_trung`. Hợp tất cả polygon của mỗi annotation trước khi so. Không dùng bbox/area metadata thay mặt nạ pixel.
3. **Đầu ra:** thêm qua `flag()` các cột phan=oms, doi_tuong=image_id, vi_tri=ann=<id>[;<id>...], quy_tac đúng bảng mã, muc=cao, bai=Bài 2; chi_tiet gồm seat, ID/điểm/tọa độ hoặc số pixel giao để người kiểm mở ảnh. Mỗi cặp mask chỉ báo một lần, gộp các cổ tay trúng cùng mask.
4. **Ràng buộc:** chỉ sửa hàm `todo6_bai2_mat_na`, giữ nguyên dữ liệu và hàm chung; không đọc ảnh/video trong checker, lấy kích thước từ COCO. Dùng Pillow và NumPy theo gợi ý TODO-6 và requirements.txt. Không coi can_review=true ở trẻ là lỗi. Không dùng vị trí ghế nhớ từ Day22. Không suy ra cờ tự động là lỗi đã được người học xác nhận. Ràng buộc thư viện chuẩn/<15 dòng trong mẫu minh họa không được áp cho toàn bộ TODO-6 vì đề này yêu cầu phép toán mặt nạ Pillow/NumPy.

## 5 ca sai cố ý và 5 ca đúng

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

Kết quả: bộ SAI có đủ **5/5 cờ**, bộ ĐÚNG có **0/5 cờ**. Chi tiết máy đọc được: `ket-qua/vinh/thu_prompt.json`.

Lệnh: `python -m unittest discover -s tests -p test_todo6.py -v`.
Thử bổ sung: đúng 30% không cờ, 40% có cờ, mẫu số là mask nhỏ hơn; union đa polygon; cổ tay âm/thiếu tọa độ; không trộn ảnh; lap không chịu quy tắc phủ cổ tay.

## Các bước chỉnh và giới hạn sau thử

- Trước triển khai, hàm còn `pass`: cả 5 ca sai không tạo cờ; lưu ý này mô tả baseline thật, không phải một phiên bản AI từng sinh lỗi khác.
- Bản triển khai dùng raster polygon thay vì bbox; Visible cần cả hai trạng thái bằng 0. Kiểm biên tọa độ trước khi truy cập NumPy để tọa độ âm không trỏ sang cuối ảnh. Dùng so nguyên `overlap*10 > smaller*3` cho ngưỡng nghiêm ngặt.
- Bộ thử không phát hiện lỗi cần sửa tiếp trong hàm sau triển khai; không tự khai một vòng sửa AI không xảy ra. Ảnh minh chứng được chỉnh ROI và tách chú thích sau khi thấy crop đầu của image 19 chưa chứa vùng lỗi; việc đó không đổi thuật toán hoặc dữ liệu nhãn.
- Trên CAB-L01: riêng TODO-6 tạo 4 cờ, khớp 2/2 lỗi TODO-6 trong đáp án, 2 cờ không khớp loại lỗi (precision 50%, recall 100%). Image 3 cần sửa seat; image 13 cần xem belt do thân bị che. Giữ kết quả này, không bỏ quy tắc để tăng điểm trên đáp án luyện.
- Trên CAB-B01 không có đáp án: 5 cờ là yêu cầu xem ảnh, không phải precision/recall đã biết. Kết quả đối chiếu ảnh được ghi trong issue list với nguồn hỗ trợ Codex, chờ Vinh/Nam kiểm chéo.
