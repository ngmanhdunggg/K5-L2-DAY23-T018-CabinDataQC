# Báo cáo cá nhân · Day 23

- MSSV: 2A202603197
- Họ và tên: Nguyễn Mạnh Dũng
- Nhóm: T018 · L2
- Vai trò: Lead
- Ngày cập nhật: 09/12/2026

## Phần việc và bằng chứng

- Điền phân công 5 thành viên trong TEAM.md.
- Tạo môi trường .venv Python 3.11.9; cài requirements và OpenCV để đọc video. Phiên bản thư viện: ket-qua/baseline/environment.txt.
- Thêm src/chay_lead.py để chạy test, checker hai lô, grader lô luyện và lưu thống kê cùng SHA256 script; baseline được bảo vệ khỏi ghi đè sau khi chạy xong.
- Chạy 8 test có sẵn: pass. Đây là kiểm tra hồi quy của bộ công cụ, không chứng minh TODO-1–7 đã hoàn thành.
- Baseline CAB-L01: 30 cờ, 8 lỗi bắt đúng, 22 cờ nhầm; precision bắt buộc 26,7%, recall 30,8%, chưa đạt mục tiêu. Xem ket-qua/baseline/grader_CAB-L01.txt.
- Baseline CAB-B01: 64 cờ (59 hồ sơ, 2 DMS, 3 OMS), đều mức cao. Chưa coi đây là report cuối.
- Chạy thành công ba lệnh demo xem.py: EAR cab_9002, DMS cab_9002 frame 85, OMS ảnh 9; tạo được PNG. Việc xuất ảnh không đồng nghĩa đã kiểm tay tất cả cờ ảnh.
- Đối chiếu trực tiếp manifest CAB-B01 và ghi 4 issue I-DUNG-001–004 trong ket-qua/issue_list_dung.csv: 2 lỗi thật, 2 hợp lệ.

## Điều rút ra

Cờ danh tính cho cab_2019.mp4 là nhầm: ghi chú chỉ nói “GPS tắt khi thu”, không chứa tọa độ. Cờ thiếu phiếu của syn_0001.png cũng nhầm vì source=synth. Cần đọc dữ liệu gốc trước khi kết luận; không sửa hoặc xóa hàng loạt theo cờ.

## Kết quả sau tích hợp

- Đã tích hợp TODO-1–7 từ bốn thành viên; xử lý merge TODO-7 của Mạnh, không thay dữ liệu đầu vào.
- 19 test pass; CAB-L01 precision 89,7%, recall 100%, điểm luyện 40/40. Không đồng nhất với điểm chấm cuối CAB-B01.
- Tái tạo report CAB-B01: 54 cờ; ghép 48 dòng issue, có 47 cờ khác nhau đối ứng, không thiếu issue cho 11 cờ OMS cao.
- Bổ sung I-DUNG-005–007, ảnh tại ket-qua/issue/dung/: sai seat person18, ca tuổi tại S1 cần xác nhận, thiếu belt person85. Việc đối chiếu ảnh có AI hỗ trợ, chưa ghi nhận thay cho kiểm tay của sinh viên.
- Hoàn thiện Ô 4 với quyết định Hold và giới hạn bằng chứng; lưu audit tự động và lệnh chạy lại.

## Việc người học còn cần hoàn tất

Xem và xác nhận trực tiếp bằng chứng được AI hỗ trợ, nhất là ca Vinh và ba ca OMS của lead; xử lý I-DUNG-006, xác nhận đủ mẫu kiểm tay theo yêu cầu bài. Tự điền Ô 5 và nộp riêng LMS. Không khai đã nộp hoặc đã kiểm tay khi chưa làm.