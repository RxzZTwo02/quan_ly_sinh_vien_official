# 01 — Tổng quan

## 1. Mục tiêu
Website giúp cán bộ quản lý đào tạo theo dõi trên **một trang duy nhất**:
- hồ sơ sinh viên;
- danh mục môn học;
- bảng điểm theo học kỳ;
- học phí và công nợ;
- số liệu tổng quan (KPI) và biểu đồ.

## 2. Phạm vi
**Trong phạm vi**
- Thêm / sửa / xóa / tìm kiếm sinh viên.
- Thêm / sửa / xóa / tìm kiếm môn học.
- Nhập, sửa, xóa, tìm kiếm điểm; tự tính điểm tổng kết.
- Nhập, sửa, xóa, tìm kiếm học phí theo học kỳ; tự tính số còn nợ.
- Kiểm tra dữ liệu nhập ở back-end (độ dài, định dạng mã, họ tên, lớp, email…), báo rõ ô nào sai.
- Dashboard: 4 thẻ KPI, 3 biểu đồ.
- Tự nạp dữ liệu mẫu khi database rỗng (tắt bằng `SEED_DATA=no`).

**Ngoài phạm vi** (chưa có trong mã)
- Đăng nhập, phân quyền người dùng.
- Phân trang, xuất Excel/PDF, nhập dữ liệu hàng loạt.

## 3. Người dùng
| Vai trò | Mô tả |
|---|---|
| Người quản lý (giảng viên) | Người duy nhất dùng giao diện web; mọi người truy cập được trang đều có toàn quyền. Đăng nhập / phân quyền là hướng phát triển ([07](07-han-che.md) L-10). |
| Hệ thống khác (tùy chọn) | Gọi trực tiếp REST API của back-end, có thể yêu cầu `X-API-Key`. |

## 4. Kiến trúc
```
Trình duyệt ──HTTP (HTML form)──▶ Front-end Flask :5000 ──REST/JSON (requests)──▶ Back-end Flask API :5001 ──PyMySQL──▶ MySQL (qlsv)
```
- **Front-end** (`frontend/`): render HTML bằng Jinja, xử lý form, kiểm tra CSRF. **Không truy cập DB**; mọi dữ liệu lấy qua API, gọi phía server nên trình duyệt không gọi thẳng back-end.
- **Back-end** (`backend/`): REST API JSON, kiểm tra dữ liệu, truy vấn MySQL. Khi khởi động tự tạo database `qlsv` và các bảng, nạp dữ liệu mẫu nếu database rỗng (xem [03](03-co-so-du-lieu.md) mục 8).
- **CSDL**: MySQL 8 (Laragon khi chạy trực tiếp, image `qlsv-mysql:8.4` build từ `mysql:8.4` khi chạy Docker).

### Luồng xử lý một thao tác ghi (ví dụ thêm sinh viên)
1. Trình duyệt `POST /save` (form + `csrf_token`) tới front-end.
2. Front-end kiểm tra CSRF, gọi `POST /api/students` (JSON) tới back-end.
3. Back-end kiểm tra dữ liệu (sai thì trả `400` liệt kê từng ô sai, BR-19), ghi MySQL trong một transaction, trả `{"message": ...}` hoặc `{"error": ...}`.
4. Front-end lưu thông báo thành công / lỗi vào session (flash) rồi chuyển hướng `302` về `/` (mẫu Post/Redirect/Get). Thông báo hiện một lần ở trang tiếp theo, không nằm trên URL.
5. Trang chủ gọi lại các API đọc và hiển thị thông báo.

Khi trình duyệt bật JavaScript, bước 1 được gửi bằng `fetch` thay vì gửi form thông thường. Trang trả về ở bước 5 không thay cả cửa sổ; chỉ các vùng dữ liệu được thay tại chỗ (xem [05](05-giao-dien.md) mục 6). Phía server xử lý giống hệt khi tắt JavaScript.

## 5. Công nghệ
| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ | Python 3.12+ |
| Web framework | Flask 3.1, phục vụ bằng Waitress 3.0 |
| Kết nối DB | PyMySQL 1.1 (+ `cryptography` 51.0 cho xác thực MySQL 8) |
| Gọi API | `requests` 2.32 |
| Cấu hình | `python-dotenv` 1.2 |
| Biểu đồ | Chart.js 4.4.9 (CDN jsDelivr) |
| Đóng gói | Docker, Docker Compose |

## 6. Cấu trúc mã nguồn
```
quan_ly_sinh_vien_official/
├── backend/
│   ├── sql/
│   │   ├── schema.sql          # lược đồ bảng
│   │   └── seed.sql            # dữ liệu mẫu (nạp khi DB rỗng)
│   ├── app.py                  # route REST API, kiểm tra dữ liệu, tìm kiếm, xử lý lỗi
│   ├── db.py                   # kết nối, transaction, khởi tạo/seed DB
│   ├── config.py               # đọc biến môi trường / .env
│   ├── requirements.txt        # thư viện Python của back-end
│   ├── .env.example            # mẫu cấu hình
│   ├── .gitignore              # bỏ qua .venv, __pycache__, .env
│   ├── .dockerignore           # file không chép vào image
│   └── Dockerfile              # image back-end, user appuser
├── frontend/
│   ├── templates/
│   │   └── index.html          # giao diện một trang + Chart.js + script cập nhật tại chỗ
│   ├── app.py                  # route giao diện, CSRF, chế độ sửa, giữ tìm kiếm, thông báo, trang lỗi
│   ├── api_client.py           # gọi back-end bằng requests
│   ├── requirements.txt        # thư viện Python của front-end
│   ├── .env.example            # mẫu cấu hình
│   ├── .gitignore              # bỏ qua .venv, __pycache__, .env
│   ├── .dockerignore           # file không chép vào image
│   └── Dockerfile              # image front-end, user appuser
├── mysql/
│   └── Dockerfile              # image qlsv-mysql:8.4 (mysql:8.4 đã gỡ mysql-shell, gosu)
├── specs/                      # tài liệu đặc tả (thư mục này), báo cáo kiểm thử
├── compose.yaml                # mysql + backend + frontend
├── .env.example                # mẫu biến cho Docker Compose (sao chép thành .env)
├── .gitignore                  # bỏ qua /.env ở thư mục gốc
└── README.md                   # hướng dẫn cài đặt, chạy, xử lý sự cố
```
