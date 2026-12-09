# Ô 4 — QC lô CAB-B01

Người tổng hợp: Nguyễn Mạnh Dũng · 2A202603197 · T018 · L2 · 09/12/2026.

## 1. Máy quét gì

Đã tích hợp TODO-1–7 của Nam, Khởi, Vinh và Mạnh. Không thay dữ liệu đầu vào. Phiên bản script và thống kê lưu tại ket-qua/hien-tai/summary.json.

| Phần | Số mục quét | Số cờ | Mức cao |
| --- | --- | --- | --- |
| Hồ sơ | 354 dòng manifest, đối chiếu phiếu/chia tập/ma trận | 27 | 24 |
| DMS | 8 clip, 2880 frame; sự kiện và landmark mặt | 15 | 13 |
| OMS | 40 ảnh, 264 annotation; box, mask và pose | 12 | 11 |
| Tổng | | 54 | 48 |

CAB-L01: baseline precision 26,7%, recall 30,8%; sau tích hợp precision 89,7%, recall 100% (26/26 lỗi bắt buộc), điểm script luyện 40/40. Đây là điểm lô luyện, không phải điểm Coach chấm CAB-B01. 19 test pass. Log tại ket-qua/baseline/ và ket-qua/hien-tai/.

## 2. Bằng chứng và phạm vi xác nhận

- Ghép 48 dòng issue từ Nam (24), Khởi (8), Vinh (5), Mạnh (4), Dũng (7), mã không trùng; 47 cờ khác nhau của report cuối có issue đối ứng. Có dòng trùng cùng cờ giữa các nguồn, không cộng thành số lỗi riêng biệt.
- Đủ issue đối ứng cho toàn bộ 11 cờ OMS cao; cả cờ pose mức tb cũng có bằng chứng. Ảnh và đường dẫn đã kiểm tồn tại; xem ket-qua/hien-tai/audit.json.
- Kết luận trong hồ sơ bàn giao: 45 dòng loi_that, 2 hop_le, 1 can_xac_nhan. Đây là tổng hợp kết luận đã ghi, không phải precision độc lập hay xác nhận người học đã mở toàn bộ ảnh.
- Hồ sơ có hỗ trợ AI. Đặc biệt 5 ca Vinh ghi rõ chưa có xác nhận kiểm tay trực tiếp của thành viên. Lead đối chiếu thêm ảnh OMS 3/9/12 bằng AI; không ghi thay sinh viên rằng đã kiểm tay. Trước khi nộp, thành viên phải tự xác nhận các ca này trên ảnh/video/bảng để bảo đảm yêu cầu ít nhất 20 cờ kiểm tay và toàn bộ OMS cao.
- I-DUNG-005: cờ trùng ghế đúng nhưng sửa seat của person18 từ S5 về S4, không xóa người. I-DUNG-006: giữ can_xac_nhan cho age=child ở S1; không đổi tuổi chỉ từ sơ đồ. I-DUNG-007: person85 thiếu belt trong JSON.
- Mẫu ngoài cờ: Nam đối chiếu 5 file trong phạm vi phiếu/chia tập (ket-qua/mau_hop_le_ngoai_co_nam.csv), không thấy lỗi trong phạm vi đó. Chưa có mẫu ảnh/video ngoài cờ đủ cơ sở ước lượng lỗi nhãn lọt toàn lô; không ghi tỷ lệ lỗi lọt bằng 0.

## 3. Rủi ro và giới hạn

- Precision lô luyện tính theo grader với cơ chế xử lý cờ trùng, không lấy 26/39 trực tiếp. Ba cờ bị tính nhầm: ghi chú GPS không tọa độ và hai cờ thiếu mask cần người xem quyết định hướng sửa.
- Chưa triển khai phần tùy chọn: landmark ngoài box/nhảy điểm, seat theo hông và thiếu nhãn trẻ. Recall 100% chỉ áp dụng lỗi bắt buộc CAB-L01, không bảo đảm toàn bộ lỗi CAB-B01.
- Script không tự đánh giá đầy đủ box lỏng, mask sai biên hoặc tuổi người trong hình mô phỏng. Không sửa hàng loạt theo cờ; không thay dữ liệu lo/ và luyen/.

## 4. Quyết định lô

**Hold**: chưa phát hành CAB-B01.

Lý do: hồ sơ có lộ tên/tọa độ (I-DUNG-002/003), vấn đề phiếu/chia tập theo NAM-001–024; nhãn DMS cần sửa theo DMS-01–08; mask/seat/belt theo VINH-001–005; pose theo MANH-001–004; còn ca tuổi/ghế lái I-DUNG-006 và xác nhận trực tiếp bằng chứng còn thiếu.

Trước khi phát hành: người phụ trách xác nhận bằng chứng; lập bản sửa được phép cho metadata/phiếu/chia tập và nhãn; chạy QC lại trên bản sửa, đóng issue và rà soát mẫu ngoài cờ. Giữ nguyên bộ đầu vào lab trong repo. Từng người tự nộp URL fork và Ô 5 riêng LMS; báo cáo này không xác nhận đã nộp LMS.