# Báo cáo cá nhân · Day 23

- **MSSV:** 2A202603219
- **Họ và tên:** Hoàng Quốc Mạnh
- **Tên nhóm:** T018 (L2)

## Phần việc và bằng chứng

### 1. TODO-7 · Cấu trúc pose OMS (`src/kiem_cabin.py`, hàm `todo7_bai4_pose`)

Tôi nối mỗi box `person` trong `instances_default.json` với `pose_points.csv` qua `person_ann_id`. Một điểm được tính là Visible khi có toạ độ, `occluded=0` và `outside=0`. Mã quy tắc lấy theo `docs/ma-quy-tac.md`:

| Mã | Điều kiện cờ | Mức |
| --- | --- | --- |
| `thieu_pose` | person không có dòng nào trong `pose_points.csv` | cao |
| `pose_occ_out` | có điểm vừa `occluded=1` vừa `outside=1` | cao |
| `pose_thieu_scope` | dưới 6 điểm Visible (`NGUONG_POSE_VISIBLE`), vẫn còn ít nhất một mốc đầu 1–5 Visible, nhưng scope không ghi `UNCERTAIN_SCOPE` | tb |
| `pose_dao_lr` | `x(7) ≥ x(6)` (vai) hoặc `x(13) ≥ x(12)` (hông); chỉ xét khi cả hai điểm có toạ độ | cao |

Hàm cố ý **không kiểm cổ tay hay khuỷu**: khoanh tay làm cổ tay bắt chéo, và đó là ca hợp lệ (`CAB-L01-024`, ảnh 11, ann=63 không bị cờ).

**Kết quả trên lô luyện `luyen/CAB-L01`** (chi tiết trong `ket-qua/ca-nhan/2A202603219/ket_qua_luyen_manh.txt`, report tại `ket-qua/ca-nhan/2A202603219/report_CAB-L01_sau_manh.csv`):

| | Trước TODO-7 | Sau TODO-7 |
| --- | --- | --- |
| Precision / recall bắt buộc | 95.7% / 84.6% (22/26) | 96.0% / 92.3% (24/26) |
| Điểm script bắt buộc | 33/40 | 40/40 |
| `pose_dao_lr` | 0/1 | 1/1 (ảnh 10, ann=54) |
| `pose_thieu_scope` | 0/1 | 1/1 (ảnh 12, ann=69) |

TODO-7 không gây cờ nhầm nào. Cờ nhầm duy nhất còn lại là `CAB-L01-032` (chữ "GPS" không kèm toạ độ), đến từ checker danh tính cơ bản. Unit test `tests/`: 12/12 pass.

### 2. Kiểm tay cờ pose trên lô `lo/CAB-B01`

Tôi chạy script trên lô chấm (`ket-qua/ca-nhan/2A202603219/report_CAB-B01_manh.csv`) được 4 cờ pose, trong đó 3 cờ mức `cao`. Tôi mở cả 4 bằng `python src/xem.py oms lo/CAB-B01 <image_id>`, cắt vùng lỗi vào `ket-qua/issue/manh/` và ghi vào `ket-qua/ca-nhan/2A202603219/issue_list_manh.csv`:

- `MANH-001` (ảnh 23, ann=160, `pose_dao_lr`): người ghế S2 bị đánh số ngược cả người. Điểm chẵn (R) nằm bên trái ảnh, ngược với người S1 cùng ảnh. Cần đổi lại số theo ảnh (`oms_23_ann160.png`).
- `MANH-002` (ảnh 26, ann=180, `pose_occ_out`): điểm 14 (gối) nằm trong khung, bị lưng ghế trước che. Cần ghi `occluded=1, outside=0`, giống điểm 15 đối xứng (`oms_26_ann180.png`).
- `MANH-003` (ảnh 28, ann=194, `pose_thieu_scope`): người ghế S4 chỉ thấy đầu, 5/17 điểm Visible, scope trống. Cần ghi `UNCERTAIN_SCOPE` (`oms_28_ann194.png`).
- `MANH-004` (ảnh 31, ann=206, `thieu_pose`): người ghế S3 thấy rõ đầu, vai, tay nhưng không có skeleton. Cần bổ sung 17 điểm (`oms_31_ann206.png`).

Cả 4 cờ đều là lỗi thật. Tôi chỉ đề xuất việc cần làm, không sửa dữ liệu đầu vào.

## Điều rút ra

Quy tắc trái/phải dễ cờ nhầm nhất. Nếu so mọi cặp L/R (kể cả cổ tay 10/11), mọi ca khoanh tay đều bị cờ, như ann=63 của lô luyện: cổ tay bắt chéo nhưng vai và hông vẫn đúng phía. Vì vậy tôi chỉ so vai 6/7 và hông 12/13, là hai cặp gắn với thân và không đổi phía khi tay cử động.

Ngược lại, khi có cờ `pose_dao_lr`, tôi mở ảnh để phân biệt hai trường hợp. Một là đánh số ngược cả người, sửa bằng cách hoán đổi mọi cặp. Hai là chỉ đặt nhầm một khớp, chỉ sửa đúng khớp đó. Ở ann=160 (ảnh 23), đầu, tay, chân đều đảo cùng lúc nên là trường hợp thứ nhất.

Phần có thể bỏ lọt: script chỉ kiểm thứ tự trái/phải, không kiểm điểm có nằm đúng vị trí cơ thể không. Một skeleton đúng phía nhưng lệch khỏi người (ví dụ hông đặt lên tay vịn) sẽ không bị cờ. Muốn bắt phải mở ngẫu nhiên vài ảnh ngoài cờ, hoặc thêm kiểm "điểm nằm trong box person".
