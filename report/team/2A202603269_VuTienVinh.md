# Báo cáo cá nhân · Day 23

- MSSV: 2A202603269
- Họ và tên: Vũ Tiến Vinh
- Nhóm: T018 · L3
- Phần việc: TODO-6 mặt nạ dây an toàn OMS; kiểm chéo TODO-7 pose của Hoàng Quốc Mạnh.
- Phương thức: Triển khai, chạy kiểm thử, đối chiếu ảnh mô phỏng và soạn báo cáo. Đây là các kết luận hình ảnh tôi rà soát bên dưới .

## Phần việc và bằng chứng

Đã triển khai `todo6_bai2_mat_na()` trong [src/kiem_cabin.py](../../src/kiem_cabin.py): đối chiếu belt=fastened với diagonal cùng ghế, kiểm cổ tay 10/11 Visible trong mặt nạ dây chéo, kiểm hai mặt nạ chồng >30% diện tích mặt nạ nhỏ hơn. Mặt nạ được raster từ tất cả polygon bằng Pillow/NumPy, theo kích thước ảnh COCO; không lấy bbox hoặc cột area làm diện tích pixel. Checker không thay dữ liệu đầu vào và không mở ảnh/video.

Kiểm thử tại [tests/test_todo6.py](../../tests/test_todo6.py), gồm 5 lỗi cố ý, 5 ca hợp lệ và các ca biên về Visible, ảnh độc lập, tọa độ âm, đa polygon và đúng ngưỡng 30%. Cả bộ test của repo chạy **15 test, 0 lỗi**. Quy tắc AI, prompt và kết quả thử ở [prompt_ai.md](../../ket-qua/prompt_ai.md).

| Lô luyện CAB-L01 | Trước TODO-6 | Sau TODO-6 |
|---|---:|---:|
| Tổng cờ script hiện tại | 30 | 34 |
| Precision bắt buộc toàn script | 26,7% | 29,4% |
| Recall bắt buộc toàn script | 30,8% (8/26) | 38,5% (10/26) |

Riêng TODO-6: 4 cờ, khớp 2/2 lỗi cùng loại trong đáp án, 2 cờ không khớp; precision 50%, recall 100%. Lô luyện không có lỗi mask trùng trong đáp án; quy tắc đó được kiểm bằng các ca tạo có chủ đích. Kết quả và CSV trước/sau ở [ket_qua_luyen.json](../../ket-qua/ca-nhan/2A202603269/ket_qua_luyen.json). Toàn script chưa đạt mục tiêu nhóm vì TODO-1–5/7 vẫn chưa triển khai; không coi chỉ số TODO-6 là chỉ số chung.

Đã chạy script hiện tại trên CAB-B01, tạo [report_CAB-B01.csv](../../ket-qua/report_CAB-B01.csv): 69 cờ tổng, trong đó TODO-6 có 5 cờ mức cao. Đây là snapshot bàn giao, lead cần tái tạo sau tích hợp toàn bộ TODO.

Đã đối chiếu ảnh gốc và overlay cho toàn bộ **5/5 cờ TODO-6** (5 ảnh), ghi [issue_list.csv](../../ket-qua/issue_list.csv) theo mẫu đủ 11 cột:

| Issue | Ảnh / annotation | Quan sát và đề xuất |
|---|---|---|
| VINH-001 | 17 / person 117 | S2 fastened, có dây chéo nhìn thấy nhưng chỉ còn mask lap 118; đề xuất bổ sung mask diagonal phần thấy được. |
| VINH-002 | 19 / mask 131;132 | Hai lap cùng ghế phủ cùng dây: giao 1806/1971 pixel mask nhỏ hơn = 91,6%; đề xuất bỏ mask trùng sau kiểm chéo. |
| VINH-003 | 21 / mask 146, person 145 | Cổ tay 10 Visible (996,8;597) nằm trong polygon, ảnh cho thấy bàn tay che dây; đề xuất trừ phần tay khỏi mask. |
| VINH-004 | 33 / person 219 | Vùng ngực/hông S5 bị tấm che tối, chưa có căn cứ fastened; đề xuất belt=unknown, không vẽ thêm dây khuất. |
| VINH-005 | 38 / person 246 | Person ghi S4 nhưng hông ở S3, dây diagonal 247 và lap 248 đều S3; đề xuất sửa seat person theo hông rồi chạy lại. |

Ảnh minh chứng [VINH-001](../../ket-qua/issue/2A202603269/VINH-001.png), [VINH-002](../../ket-qua/issue/2A202603269/VINH-002.png), [VINH-003](../../ket-qua/issue/2A202603269/VINH-003.png), [VINH-004](../../ket-qua/issue/2A202603269/VINH-004.png), [VINH-005](../../ket-qua/issue/2A202603269/VINH-005.png) có ROI và ID/tọa độ ảnh gốc. Các giá trị sửa là đề xuất trong issue; nhãn đầu vào giữ nguyên.

Đối chứng ngoài cờ TODO-6: image 20, person 136, diagonal 137, lap 138; cổ tay Visible ở ngoài mặt nạ dây chéo, giữ nguyên theo quy tắc cổ tay. Xem [VINH-DC01](../../ket-qua/issue/2A202603269/VINH-DC01.png). Một mẫu không đủ ước lượng tỷ lệ lỗi lọt toàn lô.

## Kiểm chéo phần pose

Hàm `todo7_bai4_pose()` của Mạnh hiện vẫn `pass`; chưa thể ký duyệt code hoặc kết quả cuối. Đã chuẩn bị đối chiếu dữ liệu độc lập trong [kiem_cheo_pose.csv](../../ket-qua/ca-nhan/2A202603269/kiem_cheo_pose.csv): lô luyện image 10/ann54 đảo vai/hông, image 12/ann69 thiếu scope; CAB-B01 image 23/ann160 đảo vai/hông, image 26/ann180 điểm 14 vừa occluded/outside, image 28/ann194 có 5 Visible thiếu UNCERTAIN_SCOPE, image 31/ann206 không pose. Các dòng theo cặp điểm không phải các cờ độc lập để cộng trùng.

Mạnh cần chạy code TODO-7, Vinh đối chiếu lại các ca này và ảnh trước khi xác nhận. Không dùng cổ tay bắt chéo làm lỗi trái/phải. Phần TODO-6 còn chờ Nam kiểm chéo theo TEAM.md.

## Điều rút ra

Cờ thiếu mặt nạ có thể phát sinh vì sai thuộc tính, không chỉ vì thiếu polygon. Image 38 có dây S3 nhưng person ghi S4; thêm mask cho S4 sẽ sửa sai chỗ. Image 33 bị che nên không đủ căn cứ kết luận đã thắt dây. Cần nhìn ảnh, nối đúng person_ann_id và dùng sơ đồ ghế của CAB-B01: S1/S3 bên phải ảnh, khác camera Day22. `can_review=true` của trẻ là hàng chờ hợp lệ.

Quy tắc cổ tay chỉ kiểm một điểm đại diện, không xác nhận toàn bộ biên bàn tay hoặc chất lượng mask. Hai mask chồng ít hơn ngưỡng, thiếu nhãn person, hoặc sai nhãn pose vẫn có thể bị bỏ lọt/báo nhầm. Không công bố chất lượng mask toàn lô từ việc bộ thử đạt.

