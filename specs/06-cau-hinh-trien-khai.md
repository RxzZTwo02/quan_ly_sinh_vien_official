# 06. Cấu hình và triển khai

## 1. Biến môi trường
Dự án có ba file `.env`, mỗi file dùng cho một cách chạy. Cả ba đều không đưa lên Git; mẫu của từng file là `.env.example` nằm cùng thư mục.

| File | Dùng khi | Ai đọc |
|---|---|---|
| `backend/.env` | Chạy trực tiếp | `backend/config.py` (`load_dotenv`) |
| `frontend/.env` | Chạy trực tiếp | `frontend/app.py` (`load_dotenv`) |
| `.env` ở thư mục gốc | Chạy Docker Compose | Docker Compose, để điền các `${…}` trong `compose.yaml` (mục 3) |

Các file này không xung đột nhau. Khi chạy Docker, `.dockerignore` loại `backend/.env` và `frontend/.env` khỏi image, và `load_dotenv` mặc định không ghi đè biến môi trường compose đã truyền vào. Khi chạy trực tiếp, không app nào đọc `.env` ở thư mục gốc.

Mục này liệt kê biến cho cách chạy trực tiếp. Giá trị mặc định khớp MySQL của Laragon nên chạy trực tiếp không cần `.env`. Biến cho Docker xem mục 3.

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

**Chạy trùng**: chạy `app.py` lần thứ hai với cùng cổng thì app dừng ngay, báo `Cổng … đang được dùng…` ([07](07-han-che.md) mục 3). Xem process đang giữ cổng bằng `Get-NetTCPConnection -LocalPort 5000,5001 -State Listen`.

**Ghi log ra file**: chạy `python app.py > log.txt 2>&1` (hoặc qua pipe) được bình thường. Cả hai app tự đặt `stdout` / `stderr` sang UTF-8 khi khởi động, nên tiếng Việt không làm app dừng vì `UnicodeEncodeError`; file log là UTF-8.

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
| `mysql` | `mysql:8.4` | `utf8mb4`; healthcheck `mysqladmin ping`; **không** mở cổng 3306 ra host (tránh xung đột Laragon); dữ liệu ở volume `mysql_data` |
| `backend` | `qlsv-backend:2.0` (build `./backend`) | Chờ `mysql` healthy; thử kết nối 30 lần; chỉ truy cập nội bộ |
| `frontend` | `qlsv-frontend:2.0` (build `./frontend`) | Mở `127.0.0.1:5000` trên host; gọi `http://backend:5001`; chờ back-end tối đa 10 giây (`API_TIMEOUT: 10`, thay cho mặc định 5) |

`backend` và `frontend` chạy bằng user `appuser` (UID 1000), không phải root. Compose ghi rõ `user: "1000:1000"`, bỏ mọi capability (`cap_drop: ALL`) và chặn nâng quyền (`security_opt: no-new-privileges:true`). Hai app chỉ đọc file trong `/app` và lắng nghe cổng trên 1024 nên không cần quyền nào thêm. `mysql` giữ cấu hình của image chính thức (tự chuyển sang user `mysql` khi chạy).

Back-end gọi MySQL qua tên service và cổng trong mạng nội bộ của compose (`DB_HOST: mysql`, `DB_PORT: 3306`). 3306 là cổng mặc định mà image `mysql:8.4` lắng nghe bên trong container. Cổng này không mở ra máy host nên không đụng MySQL 3306 của Laragon. Front-end gọi back-end theo cùng cách (`BACKEND_URL: http://backend:5001`).

### Biến trong `.env` gốc
Compose đọc `.env` cạnh `compose.yaml` (mẫu: `.env.example` ở thư mục gốc). File không bắt buộc: biến nào thiếu thì dùng giá trị mặc định trong `compose.yaml` (dạng `${TÊN:-mặc định}`).

| Biến | Mặc định | Truyền vào | Ghi chú |
|---|---|---|---|
| `MYSQL_ROOT_PASSWORD` | `qlsv_root` | `mysql` (mật khẩu root), `backend` (`DB_PASSWORD`) | Chỉ áp dụng khi volume `mysql_data` được tạo lần đầu. Đổi sau đó thì back-end dùng mật khẩu mới còn MySQL giữ mật khẩu cũ, nên phải `docker compose down -v` |
| `SECRET_KEY` | *(rỗng)* | `frontend` | Rỗng thì front-end sinh khóa ngẫu nhiên mỗi lần container khởi động |
| `API_TOKEN` | *(rỗng)* | `backend`, `frontend` | Cùng một giá trị cho hai app nên luôn khớp. Rỗng thì back-end không kiểm tra API key |
| `SEED_DATA` | `yes` | `backend` | Như ở mục 1 |

Biến được truyền vào container lúc chạy, không nằm trong image, nên Dockerfile không khai báo `SECRET_KEY` hay `API_TOKEN`. Sửa `.env` xong thì chạy `docker compose up -d` để tạo lại các container liên quan; `docker compose restart` giữ biến cũ.

### Chạy từng service
Chạy hay khởi động lại riêng một service vẫn dùng `docker compose` (`docker compose up -d backend`, `docker compose restart frontend`) để giữ cấu hình trong `compose.yaml` và `.env`. `depends_on` lo thứ tự: chạy `backend` thì compose bật `mysql` trước và chờ healthcheck đạt; chạy `frontend` thì bật cả `mysql` và `backend`. Thêm `--no-deps` thì compose bỏ qua các service phụ thuộc. Không dùng `docker run` trực tiếp: container khi đó không nhận biến từ compose, không ở chung mạng nên không gọi được `mysql` hay `backend`.

### Image
Dockerfile của cả hai app:
- dựa trên `python:3.14-slim` và cài `requirements.txt`;
- chép đúng các file mã nguồn cần chạy vào image: back-end chép thêm `sql/`, front-end chép thêm `templates/`. `.dockerignore` của từng app loại `.env`, `.venv`, `__pycache__`, `*.md`, `*.log` khỏi build context;
- đặt sẵn `API_HOST` / `FRONTEND_HOST` là `0.0.0.0` và cổng (5001, 5000);
- sau khi cài thư viện và chép mã (các bước này chạy bằng root), tạo user `appuser` (`useradd --create-home --uid 1000 appuser`) và chuyển sang user này (`USER appuser`). File trong `/app` vẫn thuộc root nên app đọc được nhưng không sửa được;
- chạy `python app.py` bằng Waitress, dưới user `appuser`.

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
| Container `backend` / `frontend` chạy bằng user thường `appuser` (UID 1000), bỏ mọi capability, chặn nâng quyền | `backend/Dockerfile`, `frontend/Dockerfile`, `compose.yaml` |

Hệ thống **không có đăng nhập**: ai truy cập được cổng 5000 đều có toàn quyền. Không mở cổng ra mạng ngoài nếu chưa bổ sung xác thực.

## 5. Kiểm tra sau khi chạy
| Kiểm tra | Kết quả mong đợi |
|---|---|
| `GET http://127.0.0.1:5001/api/health` | `{"status":"ok","database":"ok"}` |
| `GET http://127.0.0.1:5000/health` | `{"frontend":"ok","backend":{"status":"ok",...}}` |
| Mở `http://127.0.0.1:5000` | Thấy 4 thẻ KPI và 3 biểu đồ |
| Mở `http://127.0.0.1:5000/khong-co` | Trang "Lỗi 404" tiếng Việt, có link "Về trang chính" |
