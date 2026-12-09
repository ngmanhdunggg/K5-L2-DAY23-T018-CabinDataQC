# Báo cáo cá nhân · Day 23

- MSSV: 2A202603268
- Họ và tên: Vũ Hoàng Nam
- Nhóm: T018 · L3

## Phần việc và kết quả

Theo `TEAM.md`, tôi phụ trách TODO-1/2, kiểm hồ sơ và tổng hợp prompt AI; đồng thời kiểm chéo phần mặt nạ của Vinh và hồ sơ nộp của Dũng. Phần code và tài liệu có AI hỗ trợ.

| Phần việc | Kết quả hiện có | Bằng chứng |
| --- | --- | --- |
| TODO-1: phiếu đồng ý | Đã có hàm chỉ kiểm `source=real`: mã phiếu tồn tại, đúng người, đủ 6 ô, người tham gia tự tick và chưa rút. Synthetic không bị cờ thiếu phiếu. | `src/kiem_cabin.py`: `todo1_hoso_phieu` |
| TODO-2: chia tập và phân bố | Đã có hàm phát hiện synthetic trong test, người trùng train/test; đếm clip thật theo phụ kiện × ánh sáng, kể cả ô không có clip. | `src/kiem_cabin.py`: `todo2_hoso_chia_tap_ma_tran` |
| Kiểm thử | 12 test pass. Bộ thử prompt có 5 ca sai phát đúng cờ và 5 ca đúng không phát cờ. | `tests/test_hoso.py`, `ket-qua/ca-nhan/2A202603268/thu_prompt_nam.csv` |
| Hồ sơ CAB-B01 | Có 24 issue thuộc TODO-1/2, ghi tên bảng, khóa dòng, cột và hướng xử lý. Đã có đối chiếu bằng AI với dữ liệu nguồn; tôi cần xác nhận kiểm tay. | `ket-qua/ca-nhan/2A202603268/issue_list_nam.csv`: NAM-001–024 |
| Prompt AI | Đã có đủ đầu vào, quy tắc, đầu ra, ràng buộc và 10 ca thử TODO-1. Chưa có thử nghiệm của các thành viên khác để tổng hợp. | `ket-qua/prompt_ai.md` |

Trên CAB-L01, riêng TODO-1/2 phát hiện đủ 9/9 lỗi riêng biệt, không có cờ nhầm. Toàn script đạt precision 94,1%, recall 61,5%; recall chưa đạt mục tiêu 80%. Report CAB-L01 và CAB-B01 hiện có khớp với kết quả chạy lại code.

## Kết quả hồ sơ CAB-B01

- **NAM-001–017:** 2 file thiếu phiếu, 1 file gắn phiếu sai người, 14 file dùng phiếu không hợp lệ.
- **NAM-018–020:** 3 file synthetic nằm trong test.
- **NAM-021:** P002 xuất hiện ở cả train và test.
- **NAM-022–024:** ba ô thiếu clip thật: `khau_trang|dem_ir` có 7/10, `khau_trang|nang_gat` có 0/10, `khau_trang|ham` có 8/10. Chi tiết tại `ket-qua/ca-nhan/2A202603268/ma_tran_CAB-B01_nam.csv`.

Từ các issue trên, tôi đề xuất **Hold phần hồ sơ** để xử lý phiếu, chia lại tập và bổ sung clip còn thiếu. Quyết định toàn lô cần kết quả DMS/OMS và tổng hợp của lead.

## Việc còn thiếu theo phân công

- Tôi cần xác nhận kiểm tay các issue hồ sơ; chưa có xác nhận kiểm chéo TODO-1/2 của Lê Văn Khởi.
- Chưa kiểm chéo mặt nạ của Vinh vì TODO-6 còn `pass`, chưa có issue và bằng chứng để soát.
- Chưa hoàn tất soát hồ sơ nộp của Dũng: TODO-3–7 chưa triển khai, `group_report.md` còn mẫu và thiếu báo cáo của 4 thành viên khác.
- Cần bổ sung thử nghiệm AI của nhóm vào `ket-qua/prompt_ai.md` khi nhận được.

## Điều rút ra

Trường hợp `cab_2094.mp4` cho thấy không thể chỉ kiểm tra có mã phiếu: file thuộc P002 nhưng dùng C001 của P001 (NAM-005). Cần nối `manifest.csv` với `phieu_dong_y.csv` để đối chiếu `person_id`. P002 còn trùng train/test (NAM-021), nên sửa liên kết phiếu vẫn phải xử lý riêng lỗi chia tập.

Synthetic không cần phiếu nhưng không được nằm trong test. Hai điều kiện này phải kiểm riêng để tránh cờ nhầm và bỏ lọt lỗi.
