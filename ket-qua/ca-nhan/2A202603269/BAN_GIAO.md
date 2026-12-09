# Bàn giao phần Vũ Tiến Vinh — TODO-6



Phạm vi theo TEAM.md: mặt nạ dây an toàn và kiểm chéo pose. Code chỉ thay nội dung hàm TODO-6; không sửa hàm chung, TODO người khác hoặc dữ liệu đầu vào.



## Tệp



- `src/kiem_cabin.py`: hàm TODO-6 đã triển khai; `tests/test_todo6.py`: bộ thử.

- `ket-qua/report_CAB-B01.csv`: snapshot 69 cờ sau khi chỉ hoàn thành TODO-6.

- `report_CAB-B01_TODO6.csv`: 5 cờ riêng TODO-6, tất cả mức cao.

- `report_CAB-L01_truoc_vinh.csv`, `report_CAB-L01_sau_vinh.csv`, `report_CAB-L01_TODO6.csv`, `ket_qua_luyen.json`: kết quả trước/sau thật, giữ cả 2 cờ không khớp đáp án.

- `ket-qua/issue_list.csv`: 5 dòng VINH-001–005, có ID và ảnh đối chiếu trong `ket-qua/issue/`. Hướng xử lý dựa trên ảnh mô phỏng do Codex hỗ trợ đọc; cần Vinh/Nam kiểm lại, chưa có chữ ký kiểm tay của hai thành viên.

- `ket-qua/prompt_ai.md`, `thu_prompt.json`: phần thử quy tắc AI gửi Nam tổng hợp.

- `kiem_cheo_pose.csv`: dữ liệu đối chiếu độc lập cho Mạnh/Vinh, không thay report do TODO-7 của nhóm tạo.

- `report/team/2A202603269_VuTienVinh.md`: báo cáo cá nhân. Ô 5 nằm riêng trong `local/`, không lên Git.



## Chạy lại



Từ gốc repo, Python có dependency trong requirements.txt:



```powershell

python -m unittest discover -s tests -v

python src/kiem_cabin.py luyen/CAB-L01 --out ket-qua/ca-nhan/2A202603269/report_CAB-L01_sau_vinh.csv

python src/cham_report.py ket-qua/ca-nhan/2A202603269/report_CAB-L01_sau_vinh.csv luyen/dap_an_CAB-L01.csv

python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv

```



Các CSV `_TODO6` là lọc từ report đầy đủ theo `thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`. Bản trước đã được chạy/lưu trước khi thêm code; không tái tạo lịch sử từ bản sau. Ảnh evidence ghép crop gốc và overlay từ polygon/pose, ROI ghi trên ảnh, tọa độ theo ảnh 1280×800. Chỉ có sơ đồ mô phỏng của bài.



## Cần nhóm tích hợp



Toàn script lô luyện còn precision 29,4%, recall 38,5%, chưa đạt mục tiêu 70%/80%. TODO-1–5/7 còn pass, checker thiếu phiếu cơ bản vẫn đang chạy cho tới khi Nam hoàn thành TODO-1. Riêng TODO-6 có 4 cờ, 2 TP, 2 FP theo mã đáp án, recall 2/2. Không bỏ ca lệch seat hoặc thiếu căn cứ belt để làm đẹp số liệu.



Lead tái tạo report sau tích hợp, đối chiếu lại issue và toàn bộ cờ OMS cao. 5 dòng này mới đáp ứng phần được chia cho Vinh, chưa phải ít nhất 20 cờ của cả nhóm và chưa bao phủ cờ OMS cao ngoài TODO-6. Ô 4 do lead tổng hợp, chưa sửa để tránh chốt lô từ bản script chưa hoàn chỉnh.



TODO-7 còn pass: đề nghị Mạnh cung cấp code/kết quả để Vinh kiểm chéo. CSV đối chiếu có 8 dòng bằng chứng, tương ứng 6 đối tượng trên 2 lô; hai cặp vai/hông cùng person cần gộp khi report. Vinh chưa ký duyệt TODO-7, Nam chưa ký duyệt TODO-6. Chưa commit, push hoặc gửi LMS.

