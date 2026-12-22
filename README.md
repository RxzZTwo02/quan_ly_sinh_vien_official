# Website quản lý sinh viên

Website một trang để quản lý sinh viên, môn học, bảng điểm và học phí, kèm thẻ số liệu và biểu đồ thống kê. Dùng trên trình duyệt của máy tính (PC) có chuột.

Có hai cách chạy, chọn **một** trong hai:
- **Chạy trực tiếp**: cần cài Python và Laragon.
- **Chạy bằng Docker**: chỉ cần cài Docker Desktop.

## Mục lục
- [1. Tải mã nguồn](#1-tải-mã-nguồn)
- [2. Chạy trực tiếp với Laragon](#2-chạy-trực-tiếp-với-laragon)
- [3. Chạy bằng Docker](#3-chạy-bằng-docker)
- [4. Cách dùng](#4-cách-dùng)

## 1. Tải mã nguồn
Mã nguồn nằm ở https://github.com/RxzZTwo02/quan_ly_sinh_vien_official. Tải bằng cách nào cũng được.

**Cách 1: Clone bằng Git** (cần cài [Git for Windows](https://git-scm.com/download/win)). Mở PowerShell rồi chạy:
```powershell
cd D:\                                                                  # thư mục muốn đặt dự án, đổi tùy ý
git clone https://github.com/RxzZTwo02/quan_ly_sinh_vien_official.git
cd quan_ly_sinh_vien_official
```

**Cách 2: Tải file ZIP** (không cần Git):
1. Mở trang GitHub ở trên, bấm nút **Code** → **Download ZIP**.
2. Giải nén file vừa tải. Thư mục giải nén ra có tên `quan_ly_sinh_vien_official-main`.

Thư mục vừa có (`quan_ly_sinh_vien_official` hoặc `quan_ly_sinh_vien_official-main`) gọi là **thư mục dự án**. Mọi lệnh bên dưới đều chạy trong thư mục này. Cách mở PowerShell ở đó: mở thư mục bằng File Explorer, nhấp chuột phải vào chỗ trống, chọn **Open in Terminal**.

Khi có bản mới: Cách 1 thì chạy `git pull` trong thư mục dự án; Cách 2 thì tải lại file ZIP.

## 2. Chạy trực tiếp với Laragon

### Cần cài
| Phần mềm | Dùng để | Kiểm tra sau khi cài |
|---|---|---|
| [Python 3.12 trở lên](https://www.python.org/downloads/) | Chạy chương trình | Mở PowerShell, gõ `py --version` |
| [Laragon](https://laragon.org/download/) | Cung cấp MySQL (cơ sở dữ liệu) | Mở Laragon, bấm **Start All** |

Laragon có sẵn MySQL với tài khoản `root`, mật khẩu rỗng, cổng 3306. Chương trình dùng sẵn các giá trị này nên không cần cấu hình gì. Database `qlsv`, các bảng và dữ liệu mẫu do chương trình tự tạo ở lần chạy đầu.

### Bước 1: Bật MySQL
Mở Laragon, bấm **Start All**.

### Bước 2: Cài thư viện (chỉ làm lần đầu)
Chạy trong thư mục dự án:
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
cd ..\frontend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
cd ..
```

### Bước 3: Chạy chương trình
Mở **hai** cửa sổ PowerShell trong thư mục dự án và để cả hai chạy cùng lúc.

Cửa sổ 1, chạy back-end:
```powershell
cd backend
.\.venv\Scripts\python.exe app.py
```
Chạy được thì thấy dòng `Back-end API: http://127.0.0.1:5001 …`. Lần chạy đầu có thêm dòng `Đã nạp dữ liệu mẫu: 10 sinh viên, 5 môn học, …`.

Cửa sổ 2, chạy front-end:
```powershell
cd frontend
.\.venv\Scripts\python.exe app.py
```
Thấy dòng `Front-end: http://127.0.0.1:5000 …` thì mở trình duyệt tại **http://127.0.0.1:5000**.

### Dừng và chạy lại
- Dừng: nhấn **Ctrl+C** trong từng cửa sổ.
- Lần sau chỉ cần làm Bước 1 và Bước 3.
- Sau khi tải bản mới: làm lại Bước 2 (phòng khi có thư viện mới), rồi Bước 3.

### Gặp lỗi
| Thông báo | Cách xử lý |
|---|---|
| Back-end dừng ngay, báo không kết nối được MySQL | Laragon chưa bật MySQL. Bấm **Start All** rồi chạy lại back-end |
| Trang web báo "Không kết nối được back-end…" | Cửa sổ 1 (back-end) chưa chạy hoặc đã bị tắt |
| `Cổng 5000 đang được dùng…` (hoặc 5001) | Chương trình đang chạy ở cửa sổ khác, hoặc Docker đang chạy. Tắt nó trước |
| `py` is not recognized | Chưa cài Python, hoặc cần mở lại PowerShell sau khi cài |

### Dữ liệu
- Xem và sửa dữ liệu bằng phpMyAdmin hoặc HeidiSQL của Laragon, database `qlsv`. Sửa xong chỉ cần tải lại trang web.
- Không muốn dữ liệu mẫu: **trước lần chạy đầu**, sao chép `backend\.env.example` thành `backend\.env`, rồi sửa dòng `SEED_DATA=yes` thành `SEED_DATA=no`.
- Muốn về lại dữ liệu ban đầu (**mất hết dữ liệu đang có**): dừng back-end, trong phpMyAdmin chọn database `qlsv` → **Operations** → **Drop the database (DROP)**, rồi chạy lại back-end.

## 3. Chạy bằng Docker

### Cần cài
[Docker Desktop](https://www.docker.com/products/docker-desktop/). Không cần Python hay Laragon. Mở Docker Desktop và chờ đến khi nó báo đang chạy (Engine running). Kiểm tra bằng lệnh `docker compose version`.

### Chạy
Chạy trong thư mục dự án:
```powershell
docker compose up --build -d    # lần đầu: tải, build và chạy nền (mất vài phút)
docker compose ps               # kiểm tra: 3 service mysql, backend, frontend đều đang chạy
```
Mở trình duyệt tại **http://localhost:5000**. Lần chạy đầu chương trình tự nạp dữ liệu mẫu.

### Dừng và chạy lại
```powershell
docker compose down             # dừng, GIỮ dữ liệu
docker compose up -d            # chạy lại lần sau (không cần build lại)
docker compose up --build -d    # sau khi tải bản mới
docker compose down -v          # dừng và XÓA toàn bộ dữ liệu (lần chạy sau có lại dữ liệu mẫu)
```

### Lưu ý
- Dữ liệu trong Docker tách riêng với Laragon, nên phpMyAdmin của Laragon không thấy.
- Không chạy cùng lúc với cách chạy trực tiếp, vì cả hai đều dùng cổng 5000.
- Không muốn dữ liệu mẫu: **trước lần chạy đầu**, sao chép `.env.example` trong thư mục dự án thành `.env`, rồi sửa dòng `SEED_DATA=yes` thành `SEED_DATA=no`.

## 4. Cách dùng
Trang gồm các thẻ số liệu, 3 biểu đồ và 4 mục: **Sinh viên**, **Môn học**, **Bảng điểm**, **Học phí**. Mỗi mục có form nhập ở trên và bảng dữ liệu ở dưới. Bấm tên mục trên thanh menu để cuộn tới mục đó.

- **Thêm**: điền form rồi bấm nút **Thêm sinh viên** / **Thêm môn học** / **Lưu điểm** / **Lưu học phí**. **Làm mới** xóa trống form.
- **Chọn dòng**: **nhấp chuột phải** vào một dòng trong bảng. Dòng được tô vàng, nút **Sửa** và **Xóa** sáng lên. Nhấp chuột phải lần nữa để bỏ chọn.
- **Sửa**: chọn dòng, bấm **Sửa**, chỉnh trên form rồi bấm **Lưu thay đổi**. Bấm **Hủy** để thôi.
- **Xóa**: chọn dòng, bấm **Xóa**, rồi xác nhận trong hộp thoại. Xóa sinh viên thì xóa kèm điểm và học phí của sinh viên đó; xóa môn thì xóa kèm điểm của môn.
- **Tìm kiếm**: gõ một phần từ khóa (mã, họ tên, lớp, môn, học kỳ…) rồi bấm **Tìm kiếm**. Bấm **Tất cả** để về danh sách đầy đủ.
- **Nhập sai**: chương trình báo bằng tiếng Việt ngay tại ô sai, ví dụ "Cuối kỳ phải nhỏ hơn hoặc bằng 10.", và giữ nguyên dữ liệu đã nhập để sửa lại.
- **Đang nhập dở** mà bấm thao tác khác (Sửa, xóa, tìm kiếm…): chương trình hỏi **Lưu rồi tiếp tục**, **Không lưu** hay **Ở lại nhập tiếp**.
- **Điểm tổng kết** tự tính: 10% chuyên cần + 30% giữa kỳ + 60% cuối kỳ. Xếp loại: Giỏi từ 8, Khá từ 6,5, Trung bình từ 5, còn lại là Cần cố gắng. **Học phí** tự tính số còn nợ.
- Biểu đồ được tải từ Internet. Máy không có mạng thì không thấy biểu đồ, các phần khác vẫn dùng bình thường.
