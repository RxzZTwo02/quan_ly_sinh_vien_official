# Đặc tả hệ thống Quản lý sinh viên

Bộ tài liệu mô tả hệ thống **đúng như mã nguồn hiện tại** (back-end Flask API + front-end Flask + MySQL). Khi sửa mã, cập nhật file đặc tả tương ứng. Hướng dẫn cài đặt và chạy từng bước nằm ở [README.md](../README.md) của dự án.

| File | Nội dung |
|---|---|
| [01-tong-quan.md](01-tong-quan.md) | Mục tiêu, phạm vi, người dùng, kiến trúc, công nghệ |
| [02-yeu-cau-chuc-nang.md](02-yeu-cau-chuc-nang.md) | Yêu cầu chức năng và quy tắc nghiệp vụ |
| [03-co-so-du-lieu.md](03-co-so-du-lieu.md) | Lược đồ MySQL, ràng buộc, seed dữ liệu mẫu |
| [04-api.md](04-api.md) | Đặc tả REST API của back-end |
| [05-giao-dien.md](05-giao-dien.md) | Route front-end, giữ kết quả tìm kiếm, thông báo, trang lỗi, bố cục trang, chế độ sửa, hàng nút và chọn dòng, cập nhật tại chỗ, hỏi lưu dữ liệu đang nhập dở, xác nhận xóa |
| [06-cau-hinh-trien-khai.md](06-cau-hinh-trien-khai.md) | Ba file `.env` và cách chạy dùng từng file, biến môi trường, chạy trực tiếp, ghi log, Docker Compose, bảo mật |
| [07-han-che.md](07-han-che.md) | Hạn chế đã biết, hướng cải tiến, các hạn chế và lỗi đã khắc phục |

Tài liệu lịch sử (giữ nguyên như lúc viết, **không** cập nhật theo mã):

| File | Nội dung |
|---|---|
| [ke-hoach-thay-doi-kien-truc.md](ke-hoach-thay-doi-kien-truc.md) | Kế hoạch tách front-end / back-end và chuyển SQLite → MySQL (09/11/2026). Một số chi tiết đã khác mã hiện tại, ví dụ script chép dữ liệu từ SQLite đã bị bỏ. |

## Quy ước
- Nhắc tới phần khác của bộ tài liệu theo dạng `[số file](tên file) mục N`, ví dụ [02](02-yeu-cau-chuc-nang.md) mục 3 là quy tắc của Bảng điểm.
- Đường dẫn file tính từ thư mục gốc dự án.
