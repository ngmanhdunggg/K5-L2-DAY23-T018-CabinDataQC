# Quy trình tích hợp của lead

1. Thành viên bàn giao đúng hàm TODO đã phân công, kết quả chạy CAB-L01 và issue có bằng chứng. Không thay dữ liệu lo/ hoặc luyen/.
2. Lead xem diff, tích hợp từng phần; chỉ bỏ lời gọi hoso_thieu_phieu_co_ban trong main() khi TODO-1 đã được triển khai và kiểm tra. Không bỏ trước khi có phần thay thế.
3. Chạy CHAY_LEAD.cmd hoặc `.venv\Scripts\python.exe src/chay_lead.py`. Kết quả lưu trong ket-qua/hien-tai/, baseline giữ nguyên trong ket-qua/baseline/.
4. Xem tests.txt, grader_CAB-L01.txt và summary.json. Còn TODO pass hoặc precision <70% / recall <80% thì tiếp tục sửa. Danh sách TODO chỉ phát hiện khung trống, không thay việc review code.
5. Chia kiểm tay tất cả cờ OMS cao và mẫu hồ sơ/DMS, tổng ít nhất 20 cờ; mã I-DUNG dành cho lead. Giữ mã người khác riêng để tránh trùng. Sau mỗi lần đổi script, đối chiếu issue với report mới, đánh dấu cờ đã biến mất thay vì tính vào mẫu cờ cuối.
6. Kiểm thêm mẫu không bị cờ, ghi rõ cách chọn và kết quả; hoàn thành prompt AI theo mẫu và báo cáo cá nhân của từng người.
7. Khi phiên bản cuối đã được kiểm tra, chạy `.venv\Scripts\python.exe src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv`; so nội dung với report hiện tại, tổng hợp Ô 4 và quyết định lô có mã issue.
8. Soát SUBMISSION.md trước commit/push; từng người tự nộp URL và Ô 5 trên LMS. Không đưa Ô 5 lên Git.

Cập nhật ngày 09/12/2026: TODO-1–7 đã tích hợp; 19 test pass, precision 89,7%, recall 100% trên CAB-L01. Chạy src/tong_hop_lead.py sau chay_lead.py để ghép issue (nguồn Vinh giữ tại issue_list_vinh.csv), kiểm bao phủ OMS cao và cập nhật report nộp. Đọc Ô 4 để biết phần xác nhận trực tiếp còn thiếu; không coi đủ issue là đã đủ kiểm tay.
