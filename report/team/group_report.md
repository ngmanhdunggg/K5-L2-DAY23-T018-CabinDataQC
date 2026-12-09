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

- Ghép 48 dòng issue từ Nam (24), Khởi (8), Vinh (5), Mạnh (4), Dũng (7), mã không trùng; 47 cờ khác nhau của report cuối có issue đối ứng. Dòng còn lại I-DUNG-004 là cờ baseline đã hết, không tính vào mẫu report cuối.
- Đủ issue đối ứng cho toàn bộ 11 cờ OMS cao; cả cờ pose mức tb cũng có bằng chứng. Ảnh và đường dẫn đã kiểm tồn tại; xem ket-qua/hien-tai/audit.json.
- Kết luận trong hồ sơ bàn giao: 46 dòng loi_that, 2 hop_le. Đây là thống kê dòng issue, không phải precision đại diện toàn lô.
- Dũng đã xem ảnh đại diện hoặc bảng bằng chứng và xác nhận đủ 48 dòng issue; 47 dòng đối ứng với 47 cờ riêng biệt của report cuối, I-DUNG-004 là cờ baseline đã hết. Bao phủ toàn bộ 11 cờ OMS cao. Không ghi nhận đã xem mọi frame của các đoạn video. Chi tiết: ket-qua/ca-nhan/2A202603197/xac_nhan_dung.csv.
- I-DUNG-005: cờ trùng ghế đúng nhưng sửa seat của person18 từ S5 về S4, không xóa người. I-DUNG-006: Nguyễn Mạnh Dũng xác nhận sửa age=adult theo hướng dẫn học trên lớp; ghi nhận căn cứ người học, không suy đoán tuổi từ sơ đồ. I-DUNG-007: person85 thiếu belt trong JSON.
- Mẫu ngoài cờ: Nam đối chiếu 5 file trong phạm vi phiếu/chia tập (ket-qua/ca-nhan/2A202603268/mau_hop_le_ngoai_co_nam.csv), không thấy lỗi trong phạm vi đó. Chưa có mẫu ảnh/video ngoài cờ đủ cơ sở ước lượng lỗi nhãn lọt toàn lô; không ghi tỷ lệ lỗi lọt bằng 0.

## 3. Rủi ro và giới hạn

- Precision lô luyện tính theo grader với cơ chế xử lý cờ trùng, không lấy 26/39 trực tiếp. Ba cờ bị tính nhầm: ghi chú GPS không tọa độ và hai cờ thiếu mask cần người xem quyết định hướng sửa.
- Chưa triển khai phần tùy chọn: landmark ngoài box/nhảy điểm, seat theo hông và thiếu nhãn trẻ. Recall 100% chỉ áp dụng lỗi bắt buộc CAB-L01, không bảo đảm toàn bộ lỗi CAB-B01.
- Script không tự đánh giá đầy đủ box lỏng, mask sai biên hoặc tuổi người trong hình mô phỏng. Không sửa hàng loạt theo cờ; không thay dữ liệu lo/ và luyen/.

## 4. Quyết định lô

**Hold**: chưa phát hành CAB-B01.

Lý do: hồ sơ có lộ tên/tọa độ (I-DUNG-002/003), vấn đề phiếu/chia tập theo NAM-001–024; nhãn DMS cần sửa theo DMS-01–08; mask/seat/belt theo VINH-001–005; pose theo MANH-001–004; ca tuổi/ghế lái I-DUNG-006 cần sửa theo hướng dẫn trên lớp do người học xác nhận.

Trước khi phát hành: lập bản sửa được phép cho metadata/phiếu/chia tập và nhãn; chạy QC lại trên bản sửa, đóng issue và rà soát mẫu ngoài cờ. Giữ nguyên bộ đầu vào lab trong repo. Từng người tự nộp URL fork và Ô 5 riêng LMS; báo cáo này không xác nhận đã nộp LMS.
## Cập nhật xác nhận trực tiếp

Đã hoàn tất xác nhận 48 dòng issue qua ảnh đại diện/bảng trình bày trong chat. Các ranh giới sự kiện, giá trị gaze thay thế và dòng Point ID cần sửa vẫn phải rà trên dữ liệu đầy đủ trước khi áp dụng bản sửa. Ô 5 đã điền đủ 6 dòng trong local/tu_cham_2A202603197.csv; chưa nộp LMS.
