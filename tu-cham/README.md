# Tự chấm cá nhân

Thư mục chung để mỗi thành viên nộp bản tự chấm của mình. Dùng mẫu `mau/tu_cham.csv` và đặt tên `tu_cham_<MSSV>.csv`. Mỗi người chỉ sửa file của mình.

Chạy từ thư mục gốc repo bằng PowerShell, thay `<MSSV>` bằng mã sinh viên của bạn:

```powershell
git pull --ff-only
Copy-Item local/tu_cham_<MSSV>.csv tu-cham/tu_cham_<MSSV>.csv
git add -- tu-cham/tu_cham_<MSSV>.csv
git diff --cached
git commit -m "Add personal self-assessment"
git push origin main
```

Có thể tải file qua GitHub bằng **Add file → Upload files** trong thư mục này. Chỉ đưa file của chính mình lên khi đồng ý chia sẻ công khai.

Bản trên repo không thay thế việc nộp riêng Ô 5 cho Coach trên LMS theo `SUBMISSION.md`. Bản gốc trong `local/` vẫn được Git bỏ qua.
