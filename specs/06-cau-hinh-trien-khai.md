# 06 — Cấu hình và triển khai

## 1. Biến môi trường
Đọc từ biến môi trường hoặc file `.env` trong thư mục của từng app (`backend/.env`, `frontend/.env`). Mẫu: `*/.env.example`. Giá trị mặc định khớp MySQL của Laragon nên chạy trực tiếp **không cần** `.env`.

### Back-end
| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `DB_HOST` | `127.0.0.1` | Máy chủ MySQL |
| `DB_PORT` | `3306` | Cổng MySQL |
| `DB_USER` | `root` | Tài khoản MySQL |
| `DB_PASSWORD` | *(rỗng)* | Mật khẩu MySQL |
| `DB_NAME` | `qlsv` | Tên database (tự tạo) |
| `DB_CONNECT_RETRIES` | `1` | Số lần thử kết nối khi khởi động |
| `DB_CONNECT_DELAY` | `2` | Số giây giữa các lần thử |
| `SEED_DATA` | `yes` | Database rỗng thì nạp dữ liệu mẫu (`yes`) hay để trống (`no`) |
| `API_HOST` | `127.0.0.1` | Địa chỉ lắng nghe |
| `API_PORT` | `5001` | Cổng lắng nghe |
| `API_TOKEN` | *(rỗng)* | Nếu đặt, bắt buộc header `X-API-Key` |

### Front-end
| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `BACKEND_URL` | `http://127.0.0.1:5001` | Địa chỉ back-end |
| `API_TOKEN` | *(rỗng)* | Phải trùng với back-end nếu có đặt |
| `API_TIMEOUT` | `5` | Timeout (giây) khi gọi back-end |
| `FRONTEND_HOST` | `127.0.0.1` | Địa chỉ lắng nghe |
| `FRONTEND_PORT` | `5000` | Cổng lắng nghe |
| `SECRET_KEY` | ngẫu nhiên mỗi lần chạy | Khóa ký session/CSRF; nên đặt cố định |

## 2. Chạy trực tiếp (Windows + Laragon)
Hướng dẫn chi tiết từng lệnh (clone, tạo/kích hoạt/xóa venv, kiểm tra bằng CLI) nằm ở các mục *Lấy mã nguồn về máy* và *Chạy trực tiếp với Laragon* trong [README.md](../README.md). Tóm tắt:

0. Máy mới: `git clone https://github.com/RxzZTwo02/quan_ly_sinh_vien_official.git`, rồi `cd quan_ly_sinh_vien_official`. Lệnh này tải đầy đủ lịch sử commit. Không có trong repo, phải tạo lại: `.venv`, `.env`, dữ liệu MySQL.
1. Laragon → **Start All** (cần MySQL ở cổng 3306).
2. Back-end (terminal 1):
   ```powershell
   cd backend
   py -m venv .venv                                         # chỉ lần đầu
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt   # chỉ lần đầu
   .\.venv\Scripts\python.exe app.py
   ```
   Kiểm tra: `http://127.0.0.1:5001/api/health`. Database `qlsv` còn rỗng thì back-end tự nạp dữ liệu mẫu (đặt `SEED_DATA=no` trong `backend/.env` trước lần chạy đầu nếu không muốn).
3. Front-end (terminal 2): như bước 2 trong thư mục `frontend`, rồi mở `http://127.0.0.1:5000`.

**Thứ tự khởi động**: MySQL → back-end → front-end. Back-end dừng ngay khi không kết nối được MySQL (in hướng dẫn bật Laragon).

**Áp dụng thay đổi mã**: Waitress không tự nạp lại mã, và Flask (không bật debug) lưu cache template. Vì vậy sau khi sửa `.py` hoặc `templates/index.html` phải dừng (Ctrl+C) rồi chạy lại app tương ứng.

**Chạy trùng**: chạy `app.py` lần thứ hai với cùng cổng thì app dừng ngay, báo `Cổng … đang được dùng…` ([07](07-han-che.md) L-15). Xem process đang giữ cổng bằng `Get-NetTCPConnection -LocalPort 5000,5001 -State Listen`.

**Ghi log ra file**: chạy `python app.py > log.txt 2>&1` (hoặc qua pipe) được bình thường. Cả hai app tự đặt `stdout` / `stderr` sang UTF-8 khi khởi động, nên tiếng Việt không làm app dừng vì `UnicodeEncodeError` (BUG-04); file log là UTF-8.

Các lỗi thường gặp khác (venv, ExecutionPolicy, CSRF, API key…): xem mục *Xử lý sự cố* trong [README.md](../README.md).

## 3. Chạy bằng Docker Compose
```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f backend frontend
docker compose down        # giữ dữ liệu
docker compose down -v     # xóa cả volume dữ liệu
```
| Service | Image | Ghi chú |
|---|---|---|
| `mysql` | `qlsv-mysql:8.4` (build `./mysql`) | `utf8mb4`; healthcheck `mysqladmin ping`; **không** mở cổng 3306 ra host (tránh xung đột Laragon); dữ liệu ở volume `mysql_data` |
| `backend` | `qlsv-backend:2.0` (build `./backend`) | Chờ `mysql` healthy; thử kết nối 30 lần; chỉ truy cập nội bộ |
| `frontend` | `qlsv-frontend:2.0` (build `./frontend`) | Mở `127.0.0.1:5000` trên host; gọi `http://backend:5001`; chờ back-end tối đa 10 giây (`API_TIMEOUT: 10`, thay cho mặc định 5) |

Biến tùy chọn trong `.env` cạnh `compose.yaml` (sao chép từ `.env.example` ở thư mục gốc; `/.env` đã nằm trong `.gitignore` ở thư mục gốc): `MYSQL_ROOT_PASSWORD` (để trống thì dùng mặc định `qlsv_root`), `SECRET_KEY`, `API_TOKEN`, `SEED_DATA` (mặc định `yes`). `MYSQL_ROOT_PASSWORD` chỉ có tác dụng ở lần chạy đầu, khi volume `mysql_data` còn trống; muốn đổi sau đó phải xóa volume (`docker compose down -v`).

Dockerfile của cả hai app:
- dựa trên `python:3.14-slim`, chạy `apt-get upgrade` để lấy bản vá bảo mật của Debian (OpenSSL…);
- cài `requirements.txt` rồi **gỡ `pip`** (và `ensurepip`): app không cần pip lúc chạy, còn các gói pip mang theo (urllib3, msgpack, setuptools) là nguồn lỗ hổng. Vì vậy không `pip install` được bên trong container đang chạy; đổi thư viện thì sửa `requirements.txt` rồi build lại;
- chép mã nguồn vào image: back-end chép thêm `sql/`, front-end chép thêm `templates/`;
- tạo user thường `appuser` (uid 1000) và chạy bằng user này, **không** chạy bằng `root`;
- chạy `python app.py` bằng Waitress.

`mysql/Dockerfile` build image MySQL theo hai bước:
1. Từ `mysql:8.4` gốc, gỡ `mysql-shell` (`microdnf remove`) và xóa `/usr/local/bin/gosu`. Hai công cụ này chứa toàn bộ lỗ hổng Critical / High trong image gốc (mysql-shell mang theo Python với `urllib3`, `cryptography`, `pyOpenSSL` cũ; gosu build bằng Go 1.24.6 cũ). Bản thân MySQL Server không có lỗ hổng nào. Dự án và entrypoint không dùng `mysqlsh`.
2. Chép toàn bộ hệ thống file đã dọn sang image trống (`FROM scratch`), để file đã xóa không còn nằm trong layer của image gốc (trình quét vẫn tìm thấy nếu chỉ xóa ở bước 1). Image trống không kế thừa cấu hình, nên khai báo lại `PATH`, `MYSQL_MAJOR`, `MYSQL_VERSION`, `VOLUME /var/lib/mysql`, `EXPOSE 3306 33060`, `ENTRYPOINT ["docker-entrypoint.sh"]`, `CMD ["mysqld"]` giống `mysql:8.4`.

Image chạy bằng `USER mysql`: entrypoint thấy không phải root nên không gọi `gosu`. `compose.yaml` dùng image này với cùng các biến (`MYSQL_DATABASE`, `MYSQL_ROOT_PASSWORD`) và healthcheck như trước.

Vì mã được chép vào image, sau khi sửa mã hoặc `backend/sql/*.sql` phải chạy `docker compose up --build -d`.

Front-end trong Docker dùng cổng `5000` của host, nên không chạy cùng lúc với front-end chạy trực tiếp.

## 4. Bảo mật
| Biện pháp | Vị trí |
|---|---|
| CSRF token cho mọi form POST | `frontend/app.py` |
| Cookie session `HttpOnly`, `SameSite=Lax` | `frontend/app.py` |
| SQL tham số hóa; từ khóa tìm kiếm thoát `%` `_` (`LIKE … ESCAPE '!'`) | `backend/app.py` |
| Kiểm tra định dạng dữ liệu ở back-end (mã, họ tên, lớp, email), kể cả khi gọi thẳng API | `backend/app.py` (`validate_student`, `validate_subject`) |
| Thông báo đi qua session (`flash`), không đọc từ URL, nên không tạo được link chứa thông báo giả | `frontend/app.py` |
| Trang lỗi riêng của chương trình, không hiện trang mặc định của Flask | `frontend/app.py` (`handle_http_error`) |
| API key tùy chọn, so sánh thời gian hằng | `backend/app.py` |
| Jinja tự escape HTML (chống XSS) | `index.html` |
| Back-end và MySQL không mở ra ngoài khi chạy Docker; mặc định chỉ lắng nghe `127.0.0.1` | `compose.yaml`, `config.py` |
| Container chạy bằng user thường `appuser`; image đã cập nhật bản vá Debian và gỡ `pip` | `backend/Dockerfile`, `frontend/Dockerfile` |
| Image MySQL đã gỡ `mysql-shell` và `gosu` (nguồn lỗ hổng Critical / High), chạy bằng user `mysql` | `mysql/Dockerfile` |
| File `.env` chứa mật khẩu không bị commit: `/.env` ở thư mục gốc, `.env` trong `backend/`, `frontend/` đều nằm trong `.gitignore` | `.gitignore`, `backend/.gitignore`, `frontend/.gitignore` |

Hệ thống **không có đăng nhập**: ai truy cập được cổng 5000 đều có toàn quyền. Không mở cổng ra mạng ngoài nếu chưa bổ sung xác thực.

## 5. Kiểm tra sau khi chạy
| Kiểm tra | Kết quả mong đợi |
|---|---|
| `GET http://127.0.0.1:5001/api/health` | `{"status":"ok","database":"ok"}` |
| `GET http://127.0.0.1:5000/health` | `{"frontend":"ok","backend":{"status":"ok",...}}` |
| Mở `http://127.0.0.1:5000` | Thấy 4 thẻ KPI và 3 biểu đồ |
| Mở `http://127.0.0.1:5000/khong-co` | Trang "Lỗi 404" tiếng Việt, có link "Về trang chính" |
