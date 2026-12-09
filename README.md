# Website quản lý sinh viên

Ứng dụng web một trang để quản lý sinh viên, môn học, bảng điểm và học phí, kèm dashboard thống kê. Hệ thống gồm hai ứng dụng Flask (giao diện và REST API) dùng chung một database MySQL. Có thể chạy trực tiếp với Laragon hoặc chạy bằng Docker.

Mã nguồn: https://github.com/RxzZTwo02/quan_ly_sinh_vien_official

## Mục lục
- [Tính năng](#tính-năng)
  - [Quy tắc nhập liệu](#quy-tắc-nhập-liệu)
- [Kiến trúc và công nghệ](#kiến-trúc-và-công-nghệ)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Lấy mã nguồn về máy](#lấy-mã-nguồn-về-máy)
- [Chạy trực tiếp với Laragon](#chạy-trực-tiếp-với-laragon)
- [Chạy bằng Docker](#chạy-bằng-docker)
- [Dữ liệu mẫu (seed)](#dữ-liệu-mẫu-seed)
- [Biến môi trường](#biến-môi-trường)
- [REST API](#rest-api)
- [Xử lý sự cố](#xử-lý-sự-cố)
- [Tài liệu đặc tả](#tài-liệu-đặc-tả)

## Tính năng
| Mục | Thao tác | Ghi chú |
|---|---|---|
| Sinh viên | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã, họ tên hoặc lớp. Tìm kiếm chỉ lọc bảng sinh viên; ô chọn sinh viên ở Bảng điểm và Học phí vẫn đủ danh sách. Xóa sinh viên thì xóa kèm điểm và học phí của sinh viên đó. Quy tắc nhập: xem [Quy tắc nhập liệu](#quy-tắc-nhập-liệu). |
| Môn học | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã hoặc tên môn. Mã môn chỉ gồm chữ cái không dấu và chữ số (ví dụ `INT1001`). Xóa môn thì xóa kèm các bản ghi điểm của môn; hộp xác nhận báo trước số bản ghi sẽ mất. |
| Bảng điểm | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã SV, họ tên, môn học hoặc học kỳ; ô chọn môn ở form vẫn đủ danh sách. Điểm tổng kết tự tính: 10% chuyên cần + 30% giữa kỳ + 60% cuối kỳ, làm tròn 2 chữ số. Xếp loại Giỏi (≥ 8) / Khá (≥ 6,5) / Trung bình (≥ 5) / Cần cố gắng dựa trên đúng số đã làm tròn này. |
| Học phí | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã SV, họ tên hoặc học kỳ. Tự tính số còn nợ và trạng thái *Đã hoàn thành* / *Còn nợ*. Số phải đóng phải lớn hơn hoặc bằng số đã đóng. Ngày đóng học phí bắt buộc và phải là ngày có thật. |
| Dashboard | Xem | 4 thẻ KPI (tổng sinh viên, môn học, bản ghi điểm, học phí còn nợ) và 3 biểu đồ (tình hình học phí, phân loại kết quả học tập, sinh viên theo lớp). Biểu đồ phân loại luôn đủ 4 xếp loại, mỗi xếp loại một màu cố định. |

**Cách thao tác**
- **Chọn dòng**: nhấp **chuột phải** vào một dòng trong bảng để chọn. Dòng được tô vàng, nút **Sửa** (xanh lá) và **Xóa** (đỏ) ở hàng nút của form cùng mục sáng lên. Nhấp chuột phải lần nữa để bỏ chọn; khi chưa chọn dòng nào, hai nút màu đen và không bấm được. Bàn phím: Tab tới dòng rồi bấm phím Menu (hoặc Shift+F10).
- **Sửa**: chọn dòng rồi bấm **Sửa**. Dữ liệu được đưa lên form, dòng đó được đưa lên **đầu bảng** và tô vàng (có vạch cam bên trái); lưu xong hoặc bấm **Hủy** thì dòng về lại vị trí cũ. Nút lưu đổi thành **Lưu thay đổi**; nhóm nút bên trái chỉ còn **Lưu thay đổi** và **Hủy** (Sửa / Xóa bên phải vẫn giữ). Bấm **Hủy** để bỏ các thay đổi chưa lưu và thoát chế độ sửa, không hỏi lại. Đang sửa mà bấm **Sửa** bản ghi khác thì chương trình hỏi trước "Chưa hoàn tất sửa thông tin", kể cả khi chưa đổi gì. Các thao tác khác (xóa, lưu mục khác, tìm kiếm, Back) chỉ hỏi khi form đang sửa đã có thay đổi; chưa đổi gì thì thoát chế độ sửa.
- **Xóa**: chọn dòng rồi bấm **Xóa**. Luôn hỏi xác nhận trước khi xóa, bằng hộp thoại của chương trình. Hộp thoại nêu rõ bản ghi sẽ bị xóa và dữ liệu bị xóa theo (nếu có); bấm **Xóa** để xóa, **Hủy** để thôi.
- **Làm mới** (chỉ khi thêm mới): làm trống mọi ô của form để nhập lại từ đầu. Nút **Tất cả** cạnh ô tìm kiếm chỉ bỏ kết quả tìm kiếm.
- **Giữ kết quả tìm kiếm**: đã tìm ở một bảng thì kết quả được giữ khi bấm Sửa, Hủy, lưu, xóa hay tìm ở bảng khác; bản ghi đang sửa vẫn nằm trong danh sách kết quả, được tô vàng. Chỉ nút **Tất cả** của bảng đó mới đưa bảng về danh sách đầy đủ.
- **Học kỳ**: chọn trong danh sách sổ xuống, từ `HK2-2026` xuống `HK1-2024` (HK1 và HK2 của 3 năm 2024–2026). Bảng điểm và bảng học phí xếp học kỳ mới nhất lên đầu.
- **Không trùng điểm / học phí**: một sinh viên chỉ có một bản ghi điểm cho mỗi môn trong một học kỳ, và chỉ một bản ghi học phí cho mỗi học kỳ. Thêm mới hoặc sửa thành bộ đã có thì chương trình **báo lỗi** ngay tại ô Học kỳ ("Một sinh viên không thể có nhiều bảng điểm ở cùng một học kỳ." / "Một sinh viên không thể đóng nhiều học phí trong cùng một học kỳ."), không ghi đè bản ghi cũ. Muốn đổi điểm / học phí đã có thì dùng **Sửa**.
- **Tìm kiếm**: khớp một phần, không phân biệt hoa / thường. Mọi ký tự được tìm đúng như đã gõ, kể cả `%` và `_`.
- **Nhập sai**: thông báo đỏ ở đầu màn hình nêu rõ từng ô sai và sai thế nào, ví dụ "Thông tin sinh viên chưa hợp lệ: Họ tên không được để trống; Lớp tối đa 50 ký tự (đang có 51).". Trùng mã sinh viên hoặc mã môn cũng báo bằng thông báo đỏ này, ví dụ "Mã sinh viên SV001 đã tồn tại.". Form giữ nguyên dữ liệu để sửa lại.
- **Thông báo**: chỉ do chương trình tạo ra sau mỗi thao tác, hiện **một lần** (F5 không hiện lại). Thông báo không nằm trên địa chỉ trang, nên không ai gửi được link chứa thông báo giả.
- **Không tải lại trang**: bảng, thẻ KPI và biểu đồ cập nhật tại chỗ, vị trí cuộn được giữ nguyên, thông báo nổi ở đầu màn hình. Trình duyệt tắt JavaScript vẫn dùng được, khi đó trang tải lại như bình thường, Sửa / Xóa nằm ở cột **Thao tác** trên từng dòng, và nút **Xóa** sẽ xóa ngay, không có hộp xác nhận.
- **Không mất dữ liệu đang nhập dở**:
  - Bấm menu (Sinh viên, Môn học, Bảng điểm, Học phí) chỉ cuộn trang, dữ liệu đang gõ vẫn còn.
  - Đang nhập dở mà bấm Sửa / Tất cả, tìm kiếm, xóa, lưu hoặc Hủy ở mục khác hay nhấn Back, chương trình hỏi trước:
    - **Lưu rồi tiếp tục**: chưa nhập đủ thì chỉ ra ô còn thiếu và không làm tiếp.
    - **Không lưu**: bỏ dữ liệu đang nhập và làm tiếp.
    - **Ở lại nhập tiếp**: quay về ô đang nhập.
  - F5 hoặc đóng tab khi đang nhập dở thì trình duyệt hỏi "Rời khỏi trang?".
- **Biểu đồ cần Internet**: Chart.js được tải từ CDN. Không có mạng thì chỉ biểu đồ không hiển thị, các phần khác vẫn dùng được.
- **Chữ dài**: họ tên, lớp, email, tên môn dài tự xuống dòng trong bảng, nên bảng không bị tràn ra ngoài màn hình.

### Quy tắc nhập liệu
Back-end kiểm tra các quy tắc này cả khi gửi thẳng tới API; trình duyệt cũng báo sớm ngay trên ô nhập, bằng bong bóng tiếng Việt (ví dụ "Cuối kỳ phải nhỏ hơn hoặc bằng 10."), dù trình duyệt dùng ngôn ngữ nào. Ở Bảng điểm và Học phí, lỗi back-end gắn với một ô (trùng học kỳ, số phải đóng nhỏ hơn số đã đóng, thiếu ngày đóng học phí) cũng hiện thành bong bóng tại ô đó. Khoảng trắng đầu / cuối được tự cắt bỏ.

| Ô | Quy tắc | Ví dụ hợp lệ | Bị từ chối |
|---|---|---|---|
| Mã SV, Mã môn | Tối đa 20 ký tự, chỉ chữ cái không dấu và chữ số, tự chuyển in hoa, không trùng | `SV001`, `int1001` → `INT1001` | `-1`, `QA 013`, `QA/014`, `SVĐ1` |
| Họ tên | Tối đa 100 ký tự, bắt đầu bằng chữ cái; chỉ chữ cái (có dấu), khoảng trắng, `'` `.` `-` | `Nguyễn Văn An`, `O'Neil` | `12345 !@#$%`, `An1`, tên có xuống dòng |
| Lớp | Tối đa 50 ký tự, bắt đầu bằng chữ hoặc số; chỉ chữ, số, khoảng trắng, `-` `_` `.` | `CNTT1`, `K65-CNTT` | `-A`, `A/B` |
| Email | Tối đa 120 ký tự, dạng `tên@miền.đuôi`, không khoảng trắng | `an@example.com` | `@`, `a@`, `a@b`, `qa mail @ x y` |
| Tên môn | Tối đa 120 ký tự, không giới hạn ký tự | `Lập trình C++` | *(để trống)* |
| Học kỳ | Chọn trong danh sách `HK1` / `HK2` năm 2024–2026 | `HK1-2026`, `HK2-2024` | `HK3-2026`, `HK1-2023`, *(để trống)* |
| Học phí phải đóng, Đã đóng | Số từ 0, bước 1.000 đ; phải đóng ≥ đã đóng | `8000000` / `5000000` | phải đóng `1000000`, đã đóng `2000000` |
| Ngày đóng học phí | Bắt buộc, ngày có thật | `2026-02-28` | *(để trống)*, `2026-02-30` |

Bản ghi đã lưu từ trước khi có các quy tắc này vẫn hiển thị bình thường; khi sửa bản ghi đó thì phải sửa các ô cho đúng quy tắc mới lưu được.

## Kiến trúc và công nghệ
```
Trình duyệt ──HTTP──▶ Front-end Flask (:5000) ──REST/JSON──▶ Back-end Flask API (:5001) ──▶ MySQL (qlsv)
                      frontend/                               backend/                      Laragon hoặc Docker
```
- **frontend/**: giao diện (Jinja + Chart.js), form, CSRF. Không truy cập database. Mọi dữ liệu được lấy qua API của back-end, gọi từ phía server bằng `requests`, nên trình duyệt không gọi thẳng API.
- **backend/**: REST API JSON, kiểm tra dữ liệu, truy vấn MySQL bằng PyMySQL. Khi khởi động, back-end tự tạo database `qlsv` và các bảng. Nếu database còn rỗng, nó nạp [dữ liệu mẫu](#dữ-liệu-mẫu-seed).

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ, web server | Python 3.12+ · Flask 3.1 · Waitress |
| Cơ sở dữ liệu | MySQL 8 (Laragon khi chạy trực tiếp, image `mysql:8.4` khi chạy Docker) · PyMySQL |
| Biểu đồ | Chart.js 4.4.9 (tải từ CDN jsDelivr) |
| Đóng gói | Docker, Docker Compose |

## Cấu trúc thư mục
```
quan_ly_sinh_vien_official/
├── backend/                    # REST API (cổng 5001)
│   ├── sql/
│   │   ├── schema.sql          # lược đồ 4 bảng: students, subjects, grades, tuition
│   │   └── seed.sql            # dữ liệu mẫu (nạp khi database rỗng)
│   ├── app.py                  # route API, kiểm tra dữ liệu, xử lý lỗi
│   ├── db.py                   # kết nối MySQL, transaction, tạo bảng, nạp dữ liệu mẫu
│   ├── config.py               # đọc biến môi trường / backend\.env
│   ├── requirements.txt        # Flask, waitress, PyMySQL, cryptography, python-dotenv
│   ├── .env.example            # mẫu cấu hình khi chạy trực tiếp
│   ├── .gitignore              # bỏ qua .venv, __pycache__, .env
│   ├── .dockerignore           # file không chép vào image
│   └── Dockerfile              # image back-end, chạy bằng user appuser
├── frontend/                   # giao diện web (cổng 5000)
│   ├── templates/
│   │   └── index.html          # trang duy nhất: form, bảng, biểu đồ, hộp thoại, script
│   ├── app.py                  # route giao diện, CSRF, thông báo, trang lỗi
│   ├── api_client.py           # gọi back-end bằng requests
│   ├── requirements.txt        # Flask, waitress, requests, python-dotenv
│   ├── .env.example            # mẫu cấu hình khi chạy trực tiếp
│   ├── .gitignore              # bỏ qua .venv, __pycache__, .env
│   ├── .dockerignore           # file không chép vào image
│   └── Dockerfile              # image front-end, chạy bằng user appuser
├── specs/                      # tài liệu đặc tả hệ thống
├── compose.yaml                # chạy mysql + backend + frontend bằng Docker
├── .env.example                # mẫu .env cho Docker (sao chép thành .env nếu cần đổi)
├── .gitignore                  # bỏ qua file .env ở thư mục gốc
└── README.md                   # tài liệu này
```

## Lấy mã nguồn về máy
Phần này dành cho việc cài dự án trên một máy khác. Sau khi clone, máy mới có toàn bộ mã nguồn và lịch sử commit, giống hệt repo trên GitHub.

### Phần mềm cần cài
| Phần mềm | Dùng để | Kiểm tra sau khi cài |
|---|---|---|
| [Git for Windows](https://git-scm.com/download/win) | Clone mã nguồn và lịch sử commit, cập nhật bản mới | `git --version` |
| [Python 3.12+](https://www.python.org/downloads/) | Chạy back-end và front-end | `py --version` |
| [Laragon](https://laragon.org/download/) | Cung cấp MySQL 8 khi chạy trực tiếp | Mở Laragon → **Start All** |
| [Docker Desktop](https://www.docker.com/products/docker-desktop/) *(tùy chọn)* | Chạy bằng Docker, thay cho Python + Laragon | `docker compose version` |

### Clone kèm đầy đủ lịch sử commit
Mở PowerShell tại thư mục muốn đặt dự án, rồi chạy:
```powershell
cd D:\                                                                  # thư mục chứa dự án, đổi tùy ý
git clone https://github.com/RxzZTwo02/quan_ly_sinh_vien_official.git    # tải mã nguồn + toàn bộ commit
cd quan_ly_sinh_vien_official                                           # thư mục gốc của dự án
```
- `git clone` không kèm tùy chọn nào sẽ tải **toàn bộ** lịch sử commit và checkout nhánh `main`. Thư mục `quan_ly_sinh_vien_official` vừa tạo là *thư mục gốc của dự án* được nhắc tới ở các phần sau.
- Clone bằng VS Code (**Ctrl+Shift+P** → *Git: Clone*, dán địa chỉ repo) cũng tải đầy đủ lịch sử.

Nếu cần đầy đủ commit thì **không** dùng các cách sau:

| Cách | Kết quả | Khắc phục |
|---|---|---|
| GitHub → **Code** → **Download ZIP** | Chỉ có file của commit mới nhất, **không có** thư mục `.git`. Không xem được lịch sử, không `git pull` được | Xóa thư mục đó và clone lại bằng lệnh trên |
| `git clone --depth 1 …` (shallow clone) | Chỉ có commit mới nhất | Chạy `git fetch --unshallow` trong thư mục dự án để tải phần lịch sử còn thiếu |

### Kiểm tra đã có đủ lịch sử
Chạy trong thư mục gốc của dự án:
```powershell
git rev-parse --is-shallow-repository   # false = có đầy đủ lịch sử
git rev-list --count HEAD               # tổng số commit, khớp số "commits" trên trang GitHub
git log --oneline                       # danh sách commit, mới nhất ở trên (nhấn q để thoát)
```

### Những gì không có trong repo
Các thứ sau không được đưa lên Git, nên máy mới phải tự tạo:

| Thứ | Vì sao không có | Trên máy mới |
|---|---|---|
| `backend\.venv`, `frontend\.venv` | Phụ thuộc từng máy, đã nằm trong `.gitignore` | Tạo lại ở [Bước 3](#bước-3-tạo-môi-trường-ảo-venv-và-cài-thư-viện-chỉ-làm-lần-đầu) |
| `backend\.env`, `frontend\.env` | Có thể chứa mật khẩu, đã nằm trong `.gitignore` | Không cần nếu dùng Laragon mặc định. Cần đổi thì sao chép từ `.env.example` của app đó (xem [Biến môi trường](#biến-môi-trường)) |
| `.env` ở thư mục gốc | Chứa mật khẩu MySQL, `SECRET_KEY`, `API_TOKEN` cho Docker, đã nằm trong `.gitignore` | Không bắt buộc. Cần đổi thì sao chép `.env.example` ở thư mục gốc (xem [Chạy bằng Docker](#chạy-bằng-docker)) |
| Dữ liệu trong MySQL (database `qlsv`) | Dữ liệu nằm trong MySQL của từng máy, không nằm trong thư mục dự án | Back-end tự tạo database và nạp dữ liệu mẫu ở lần chạy đầu. Muốn mang dữ liệu từ máy cũ sang, xem [bên dưới](#mang-dữ-liệu-từ-máy-cũ-sang-tùy-chọn) |

### Cập nhật bản mới nhất
Khi repo trên GitHub có commit mới, chạy trong thư mục gốc của dự án:
```powershell
git pull        # tải các commit mới và cập nhật nhánh main
```
`git pull` in ra danh sách file thay đổi. Dựa vào đó:
- **`requirements.txt` thay đổi**: chạy lại lệnh `pip install -r requirements.txt` của app đó ([Bước 3](#bước-3-tạo-môi-trường-ảo-venv-và-cài-thư-viện-chỉ-làm-lần-đầu)).
- **`backend/sql/schema.sql` thay đổi**: database đã có không tự cập nhật theo, vì hệ thống không có migration. Hãy [quay về trạng thái gốc](#quay-về-trạng-thái-gốc), hoặc tự sửa bảng trong phpMyAdmin.
- **Luôn luôn**: dừng rồi chạy lại cả hai app. Với Docker, chạy `docker compose up --build -d`.

Dữ liệu đang có trong database không bị ảnh hưởng, vì dữ liệu mẫu chỉ nạp khi database rỗng.

Nếu đã sửa file trong máy và `git pull` báo *Your local changes … would be overwritten*:
1. `git stash` để cất tạm thay đổi;
2. `git pull`;
3. `git stash pop` để lấy lại thay đổi đã cất.

### Mang dữ liệu từ máy cũ sang (tùy chọn)
Clone chỉ chép mã nguồn. Muốn máy mới có đúng dữ liệu đang dùng ở máy cũ:
1. **Máy cũ, xuất dữ liệu**: phpMyAdmin → chọn database `qlsv` → tab **Export** → định dạng **SQL** → **Export**. Lưu file (ví dụ `qlsv.sql`) rồi chép sang máy mới.
2. **Máy mới, nhập dữ liệu *trước* khi chạy back-end lần đầu**:
   1. phpMyAdmin → **New** → tạo database tên `qlsv`, collation `utf8mb4_unicode_ci`.
   2. Chọn `qlsv` → tab **Import** → chọn file `qlsv.sql` → **Import**.
3. **Chạy back-end** như bình thường. Database đã có dữ liệu nên back-end giữ nguyên và không nạp dữ liệu mẫu; log in ra `Dùng dữ liệu hiện có trong database 'qlsv' (… sinh viên)…`.

Nếu đã lỡ chạy back-end trên máy mới (database đã có dữ liệu mẫu), hãy xóa database `qlsv` trước. Cách xóa xem bước 1–2 của [Quay về trạng thái gốc](#quay-về-trạng-thái-gốc). Sau đó làm lại bước 2 ở trên.

## Chạy trực tiếp với Laragon
Cần đã [lấy mã nguồn về máy](#lấy-mã-nguồn-về-máy) và cài **Python 3.12+**, **Laragon** (có sẵn MySQL 8). Các lệnh dưới đây dùng **PowerShell** và chạy từ thư mục gốc của dự án (thư mục `quan_ly_sinh_vien_official` vừa clone, chứa `compose.yaml`).

### Bước 1: Kiểm tra Python
```powershell
py --version    # phiên bản Python mặc định, cần 3.12 trở lên
py -0           # liệt kê các phiên bản Python đã cài
```
Nếu máy có nhiều phiên bản và muốn dùng đúng bản giống Docker (image `python:3.14-slim`), thay `py` bằng `py -3.14` ở bước tạo venv.

### Bước 2: Bật MySQL
Mở **Laragon** → **Start All** (hoặc chỉ bật MySQL). Laragon mặc định dùng `root`, mật khẩu rỗng, cổng 3306. Ứng dụng dùng sẵn các giá trị này nên **không cần tạo file `.env`**.

Database `qlsv`, các bảng và dữ liệu mẫu do back-end tạo tự động. Nếu không muốn có dữ liệu mẫu, hãy đọc [Dữ liệu mẫu (seed)](#dữ-liệu-mẫu-seed) **trước** khi chạy back-end lần đầu.

### Bước 3: Tạo môi trường ảo (venv) và cài thư viện (chỉ làm lần đầu)
Back-end và front-end dùng thư viện khác nhau, nên **mỗi app có một `.venv` riêng** nằm trong thư mục của app đó.

Back-end:
```powershell
cd backend
py -m venv .venv                                                 # tạo backend\.venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip          # (tùy chọn) nâng cấp pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt    # Flask, waitress, PyMySQL, cryptography, python-dotenv
.\.venv\Scripts\python.exe -m pip list                           # kiểm tra các gói đã cài
cd ..
```

Front-end:
```powershell
cd frontend
py -m venv .venv                                                 # tạo frontend\.venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt    # Flask, waitress, requests, python-dotenv
.\.venv\Scripts\python.exe -m pip list
cd ..
```

Kết quả là hai thư mục `backend\.venv` và `frontend\.venv`. Cả hai đã nằm trong `.gitignore` nên không bị đưa lên Git.

### Bước 4: Chạy chương trình
Cần **hai cửa sổ terminal** chạy song song. Thứ tự khởi động: MySQL → back-end → front-end.

Terminal 1, chạy back-end:
```powershell
cd backend
.\.venv\Scripts\python.exe app.py
```
Lần chạy đầu, khi database `qlsv` còn rỗng, màn hình sẽ in ra:
```
Database 'qlsv' đang trống, đang nạp dữ liệu mẫu từ seed.sql...
Đã nạp dữ liệu mẫu: 10 sinh viên, 5 môn học, 18 bản ghi điểm, 10 bản ghi học phí. (Không muốn dữ liệu mẫu: đặt SEED_DATA=no, xem README.)
Back-end API: http://127.0.0.1:5001  (MySQL root@127.0.0.1:3306/qlsv)
```
Từ lần chạy sau, khi database đã có dữ liệu, dòng đầu đổi thành `Dùng dữ liệu hiện có trong database 'qlsv' (… sinh viên), không nạp dữ liệu mẫu.`

Nếu không kết nối được MySQL, back-end dừng ngay và in hướng dẫn bật Laragon.

**Ghi log ra file** (tùy chọn): `.\.venv\Scripts\python.exe app.py > log.txt 2>&1`. Tiếng Việt được ghi đúng dạng UTF-8, app không bị dừng vì lỗi bảng mã.

Terminal 2, chạy front-end:
```powershell
cd frontend
.\.venv\Scripts\python.exe app.py
```
Nếu chạy được, màn hình in ra:
```
Front-end: http://127.0.0.1:5000  (back-end: http://127.0.0.1:5001)
```
Mở trình duyệt tại **http://127.0.0.1:5000**.

**Dừng chương trình**: nhấn **Ctrl+C** trong từng terminal.

**Sau khi sửa mã nguồn** (`.py`, `templates/index.html`): phải dừng rồi chạy lại app tương ứng, vì app không tự nạp lại thay đổi.

### Bước 5: Kiểm tra
Mở terminal thứ ba trong khi hai app đang chạy:
```powershell
Invoke-RestMethod http://127.0.0.1:5001/api/health            # back-end  → status: ok, database: ok
Invoke-RestMethod http://127.0.0.1:5000/health                # front-end → frontend: ok, backend: {...}
(Invoke-RestMethod http://127.0.0.1:5001/api/students).Count  # số sinh viên (10 với dữ liệu mẫu)
```

**Xem dữ liệu JSON**: mở thẳng địa chỉ API trong trình duyệt, ví dụ http://127.0.0.1:5001/api/students hoặc http://127.0.0.1:5001/api/stats, hoặc dùng `Invoke-RestMethod` (đọc đúng tiếng Việt).

**Nếu đã đặt `API_TOKEN`**: trình duyệt không gửi được header, nên hãy dùng
```powershell
curl.exe -H "X-API-Key: <token>" http://127.0.0.1:5001/api/students
```

**Xem trực tiếp trong MySQL**: dùng HeidiSQL hoặc phpMyAdmin của Laragon, mở database `qlsv`.

### Mẹo: kích hoạt venv để gõ lệnh ngắn hơn
Thay vì gõ `.\.venv\Scripts\python.exe` mỗi lần, có thể kích hoạt venv để dùng lệnh `python` / `pip` ngắn gọn:
```powershell
cd backend
.\.venv\Scripts\Activate.ps1     # đầu dòng lệnh hiện (.venv)
python app.py
deactivate                       # thoát venv khi xong
```
| Shell | Lệnh kích hoạt |
|---|---|
| PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Command Prompt (cmd) | `.venv\Scripts\activate.bat` |
| Git Bash | `source .venv/Scripts/activate` |

### Xóa và tạo lại venv
Dùng khi muốn cài lại từ đầu, ví dụ khi đổi phiên bản Python hoặc thư viện bị lỗi. Trước khi xóa, dừng hai app (Ctrl+C) và đóng các terminal đang kích hoạt venv:
```powershell
Remove-Item -Recurse -Force backend\.venv, frontend\.venv
```
Sau đó làm lại **Bước 3**.

## Chạy bằng Docker
Cần đã [lấy mã nguồn về máy](#lấy-mã-nguồn-về-máy) và cài **Docker Desktop** (đang chạy). Các lệnh chạy từ thư mục gốc của dự án; không cần cài Python hay Laragon.
```powershell
docker compose up --build -d             # build image và chạy nền
docker compose ps                        # trạng thái 3 service
docker compose logs -f backend frontend  # xem log
docker compose down                      # dừng, GIỮ dữ liệu
docker compose down -v                   # dừng và XÓA dữ liệu (volume mysql_data)
```
Mở **http://localhost:5000**.

- **3 service**: `mysql` (image `mysql:8.4`), `backend`, `frontend`.
- **Cổng**: chỉ front-end mở cổng ra máy host (`127.0.0.1:5000`). MySQL và back-end chỉ truy cập được bên trong Docker, nên không xung đột với MySQL 3306 của Laragon. Tuy vậy, đừng chạy cùng lúc với front-end chạy trực tiếp, vì cả hai đều dùng cổng 5000.
- **Quyền trong container**: `backend` và `frontend` không chạy bằng root mà bằng user `appuser` (UID 1000), tạo trong Dockerfile. `compose.yaml` còn bỏ mọi capability (`cap_drop: ALL`) và chặn nâng quyền (`no-new-privileges`). Kiểm tra bằng `docker compose exec backend id`, kết quả là `uid=1000(appuser)`.
- **Thời gian chờ**: trong Docker, front-end chờ back-end trả lời tối đa 10 giây (`API_TIMEOUT: 10` trong `compose.yaml`), thay cho 5 giây khi chạy trực tiếp.
- **Dữ liệu**: database trong Docker là database riêng, không dùng chung với `qlsv` của Laragon, nên phpMyAdmin của Laragon không thấy nó. Dữ liệu nằm trong volume `mysql_data`. Lần đầu chạy, khi volume còn trống, MySQL tạo database `qlsv` rỗng, rồi back-end tạo bảng và nạp dữ liệu mẫu. Xem dữ liệu trong Docker bằng `docker compose exec mysql mysql -uroot -p qlsv`.
- **Chạy hay khởi động lại một service**: vẫn dùng `docker compose`, ví dụ `docker compose up -d backend` hoặc `docker compose restart frontend`. Compose tự bật các service phụ thuộc theo thứ tự mysql → backend → frontend, và backend chỉ khởi động khi healthcheck báo MySQL đã nhận kết nối. Không dùng `docker run` trực tiếp, vì lệnh đó không đọc `compose.yaml` hay `.env`, nên container không nhận được cấu hình và không gọi được nhau.

### File `.env` cho Docker
Compose đọc file `.env` ở thư mục gốc (cạnh `compose.yaml`), không đọc `backend\.env` hay `frontend\.env`. Hai file đó cũng không có trong image, vì `.dockerignore` đã loại chúng. File `.env` gốc không bắt buộc: thiếu biến nào thì compose dùng giá trị mặc định viết trong `compose.yaml` (dạng `${TÊN:-mặc định}`).

Muốn đổi cấu hình thì sao chép `.env.example` ở thư mục gốc thành `.env` rồi sửa:

| Biến | Mặc định khi không đặt | Ghi chú |
|---|---|---|
| `MYSQL_ROOT_PASSWORD` | `qlsv_root` | Mật khẩu root của MySQL, compose truyền cho back-end qua `DB_PASSWORD`. Chỉ có tác dụng lúc volume `mysql_data` được tạo lần đầu: đổi sau đó thì phải `docker compose down -v` (mất dữ liệu trong Docker) rồi `up` lại, nếu không back-end sẽ báo sai mật khẩu |
| `SECRET_KEY` | *(rỗng)* | Rỗng thì front-end tự sinh khóa mới mỗi lần container khởi động, nên người dùng mất phiên đăng nhập và token CSRF sau mỗi lần restart. Nên đặt cố định |
| `API_TOKEN` | *(rỗng)* | Compose truyền cùng giá trị cho cả back-end và front-end. Rỗng thì back-end không kiểm tra API key; trong Docker ít rủi ro vì back-end không mở cổng ra máy |
| `SEED_DATA` | `yes` | Database rỗng thì nạp dữ liệu mẫu |

Sửa `.env` xong thì chạy `docker compose up -d` để compose tạo lại các container bị ảnh hưởng. `docker compose restart` dùng lại container cũ nên vẫn giữ giá trị cũ.

### Sau khi sửa mã nguồn
Sửa mã nguồn hoặc `backend/sql/*.sql` thì luôn chạy lại với `--build`, vì các file này được chép vào image.

## Dữ liệu mẫu (seed)
Không cần lệnh riêng. Mỗi lần khởi động, back-end tạo các bảng nếu chưa có (`backend/sql/schema.sql`), rồi kiểm tra dữ liệu trong database:

| Tình trạng database | `SEED_DATA=yes` (mặc định) | `SEED_DATA=no` |
|---|---|---|
| **Rỗng**: chưa tồn tại, chưa có bảng, hoặc cả 4 bảng đều chưa có dòng nào | Nạp dữ liệu mẫu từ `backend/sql/seed.sql` | Để trống |
| **Đã có dữ liệu** (dù chỉ 1 dòng ở bất kỳ bảng nào) | Giữ nguyên, **không** đọc `seed.sql` | Giữ nguyên |

Dữ liệu mẫu gồm 10 sinh viên (`SV001`–`SV010`), 5 môn học, 18 bản ghi điểm và 10 bản ghi học phí.

Sau khi nạp, mọi thao tác thêm / sửa / xóa (trên giao diện, hay trong phpMyAdmin / HeidiSQL) chỉ lưu vào MySQL. Chúng **không** được ghi ngược vào file `.sql`, nên `seed.sql` luôn là bản gốc. Back-end đọc thẳng MySQL ở mỗi request, nên sửa dữ liệu trong phpMyAdmin xong chỉ cần tải lại trang.

### Không muốn dữ liệu mẫu
Làm **trước** khi chạy back-end lần đầu:
- **Chạy trực tiếp**: sao chép `backend\.env.example` thành `backend\.env`, rồi đặt `SEED_DATA=no`.
- **Docker**: sao chép `.env.example` ở thư mục gốc thành `.env`, rồi đặt `SEED_DATA=no`.

Nếu đã lỡ chạy, hãy [quay về trạng thái gốc](#quay-về-trạng-thái-gốc) với `SEED_DATA=no`.

> Với `SEED_DATA=yes`, nếu xóa hết dữ liệu (cả 4 bảng trống) rồi khởi động lại, dữ liệu mẫu sẽ được nạp lại. Muốn dùng database trống thì đặt `SEED_DATA=no`.

### Quay về trạng thái gốc
**Cách này xóa toàn bộ dữ liệu đang có.** Muốn giữ lại thì vào phpMyAdmin, chọn `qlsv` → **Export** trước.

Trạng thái sau khi làm lại phụ thuộc vào `SEED_DATA`:

| Muốn về | `SEED_DATA` |
|---|---|
| Dữ liệu mẫu ban đầu | `yes` (hoặc không có file `.env`) |
| Database trống | `no` |

**Chạy trực tiếp (Laragon):**
1. Dừng back-end (Ctrl+C). Nếu không dừng, back-end vẫn chạy nhưng mọi request sẽ lỗi cho tới khi khởi động lại.
2. Xóa database `qlsv`. Trong phpMyAdmin: chọn `qlsv` → tab **Operations** → **Drop the database (DROP)**.

   Hoặc dùng lệnh dưới đây. MySQL của Laragon thường không nằm trong PATH; đổi `mysql-8.4.3-winx64` cho đúng phiên bản trên máy:
   ```powershell
   & "C:\laragon\bin\mysql\mysql-8.4.3-winx64\bin\mysql.exe" -uroot -e "DROP DATABASE qlsv"
   ```
3. Chạy lại back-end. Database và các bảng được tạo lại, có hoặc không có dữ liệu mẫu tùy theo `SEED_DATA`.

**Docker:** chạy `docker compose down -v` rồi `docker compose up --build -d`.

### Thử dữ liệu mẫu mà không xóa database cũ
1. Trong `backend\.env`, đặt `DB_NAME=qlsv_demo`.
2. Chạy lại back-end. Database `qlsv` cũ vẫn giữ nguyên.
3. Muốn quay về database cũ thì đổi lại `DB_NAME=qlsv`.

### Kiểm tra đã nạp dữ liệu mẫu
Một trong các cách sau:
- Log back-end có dòng `Đã nạp dữ liệu mẫu: …`.
- Mở http://127.0.0.1:5000 thấy 10 sinh viên và biểu đồ có số liệu.
- Chạy lệnh:
  ```powershell
  (Invoke-RestMethod http://127.0.0.1:5001/api/students).Count    # 10
  ```

### Sửa dữ liệu mẫu
Không import `seed.sql` thủ công vào database đã có dữ liệu, vì id trùng sẽ báo lỗi. Muốn đổi dữ liệu mẫu thì sửa `backend/sql/seed.sql`, rồi [quay về trạng thái gốc](#quay-về-trạng-thái-gốc).

File này chạy trong một transaction, nên:
- chỉ được chứa lệnh `INSERT`;
- phải chèn bảng cha (`students`, `subjects`) trước bảng con (`grades`, `tuition`);
- không được có `CREATE` / `ALTER` / `DROP`, hay `START TRANSACTION` / `COMMIT`.

Lưu ý điều này nếu thay bằng file xuất từ phpMyAdmin, vì file xuất mặc định có các lệnh đó.

## Biến môi trường
Phần này dành cho khi chạy trực tiếp. Khi chạy Docker, cấu hình nằm ở file `.env` gốc, xem [File `.env` cho Docker](#file-env-cho-docker).

Không bắt buộc, vì giá trị mặc định đã khớp với MySQL của Laragon. Khi cần đổi:
1. Sao chép `backend\.env.example` thành `backend\.env`, và `frontend\.env.example` thành `frontend\.env`.
2. Sửa giá trị trong file `.env`.
3. Khởi động lại app để áp dụng.

| App | Biến | Mặc định | Ý nghĩa |
|---|---|---|---|
| backend | `DB_HOST` / `DB_PORT` | `127.0.0.1` / `3306` | Địa chỉ MySQL |
| backend | `DB_USER` / `DB_PASSWORD` | `root` / *(rỗng)* | Tài khoản MySQL |
| backend | `DB_NAME` | `qlsv` | Tên database (tự tạo nếu chưa có) |
| backend | `SEED_DATA` | `yes` | Database rỗng thì nạp dữ liệu mẫu; `no` để bắt đầu với database trống |
| backend | `DB_CONNECT_RETRIES` / `DB_CONNECT_DELAY` | `1` / `2` | Số lần thử kết nối MySQL khi khởi động / số giây giữa các lần (Docker đặt 30 lần) |
| backend | `API_HOST` / `API_PORT` | `127.0.0.1` / `5001` | Nơi API lắng nghe |
| cả hai | `API_TOKEN` | *(rỗng)* | Nếu đặt, mọi request API (trừ `/api/health`) phải có header `X-API-Key`; hai app phải đặt giống nhau |
| frontend | `BACKEND_URL` | `http://127.0.0.1:5001` | Địa chỉ back-end |
| frontend | `API_TIMEOUT` | `5` | Số giây chờ back-end trả lời |
| frontend | `FRONTEND_HOST` / `FRONTEND_PORT` | `127.0.0.1` / `5000` | Nơi giao diện lắng nghe |
| frontend | `SECRET_KEY` | ngẫu nhiên mỗi lần chạy | Nên đặt cố định để phiên làm việc không mất khi khởi động lại |

## REST API
Back-end chạy tại `http://127.0.0.1:5001`. Body gửi lên phải là JSON object.
- Thành công: trả về `{"message": "..."}`; khi thêm mới thì kèm `"id"`.
- Lỗi: trả về `{"error": "..."}`. Lỗi dữ liệu sinh viên / môn học liệt kê từng ô sai, ví dụ `{"error": "Thông tin sinh viên chưa hợp lệ: Email không đúng định dạng (ví dụ an@example.com)."}`.
- Tham số `?q=` khớp một phần; `%` và `_` được tìm như ký tự thường.
- Phản hồi luôn có `Content-Type: application/json; charset=utf-8`, nên `Invoke-RestMethod` của PowerShell đọc đúng tiếng Việt.

Chi tiết từng endpoint, body mẫu và thông báo lỗi: [specs/04-api.md](specs/04-api.md).

| Method | Endpoint | Mô tả |
|---|---|---|
| GET | `/api/health` | Trạng thái API và kết nối DB (không cần API key) |
| GET · POST | `/api/students` | Danh sách sinh viên (`?q=` để tìm theo mã / họ tên / lớp) · thêm sinh viên |
| GET · PUT · DELETE | `/api/students/<id>` | Xem · sửa · xóa sinh viên (xóa kèm điểm, học phí) |
| GET · POST | `/api/subjects` | Danh sách (`?q=` để tìm theo mã / tên môn) · thêm môn học |
| GET · PUT · DELETE | `/api/subjects/<id>` | Xem · sửa · xóa môn học (xóa kèm điểm của môn) |
| GET · POST | `/api/grades` | Bảng điểm (`?q=` để tìm theo mã SV / họ tên / mã, tên môn / học kỳ) · thêm điểm (trùng sinh viên + môn + học kỳ thì báo lỗi 409) |
| GET · PUT · DELETE | `/api/grades/<id>` | Xem · sửa · xóa bản ghi điểm |
| GET · POST | `/api/tuition` | Học phí (`?q=` để tìm theo mã SV / họ tên / học kỳ) · thêm học phí (trùng sinh viên + học kỳ thì báo lỗi 409) |
| GET · PUT · DELETE | `/api/tuition/<id>` | Xem · sửa · xóa bản ghi học phí |
| GET | `/api/stats` | Số liệu cho thẻ KPI và biểu đồ |

| Mã lỗi | Khi nào |
|---|---|
| 400 | Dữ liệu thiếu hoặc không hợp lệ (sai [quy tắc nhập liệu](#quy-tắc-nhập-liệu), số `nan` / `inf`, học kỳ ngoài danh sách, phải đóng nhỏ hơn đã đóng, thiếu ngày đóng học phí hoặc không phải ngày `YYYY-MM-DD` có thật), body không phải JSON, sinh viên / môn học được chọn không tồn tại. Lỗi điểm / học phí gắn với một ô có thêm khóa `field` (ví dụ `{"error": "...", "field": "due_date"}`) |
| 401 | Thiếu hoặc sai `X-API-Key` (khi có đặt `API_TOKEN`) |
| 404 | Không tìm thấy bản ghi |
| 409 | Trùng mã sinh viên / mã môn học (ví dụ "Mã sinh viên SV001 đã tồn tại.", không có `field`); khi **thêm** hoặc **sửa** điểm / học phí, trùng với một bản ghi đã có (`"field": "semester"`) |
| 503 | Không kết nối được MySQL |

Front-end có thêm `GET /health` (http://127.0.0.1:5000/health), báo trạng thái của cả front-end và back-end. Trang lỗi của front-end (400, 404, 405, 500) là trang tiếng Việt của chương trình, có link "Về trang chính".

## Xử lý sự cố
| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Back-end dừng ngay, báo `Không kết nối được MySQL tại 127.0.0.1:3306…` | MySQL chưa chạy, hoặc sai tài khoản | Laragon → **Start All**; kiểm tra các biến `DB_*` trong `backend\.env` |
| Back-end dừng, báo `SEED_DATA='…' không hợp lệ` | Giá trị khác `yes` / `no` | Sửa `SEED_DATA` trong `backend\.env` |
| Trang báo `Không kết nối được back-end tại http://127.0.0.1:5001…` | Back-end chưa chạy hoặc đã dừng | Chạy back-end ([Bước 4](#bước-4-chạy-chương-trình)) rồi tải lại trang |
| Trang báo `Không kết nối được cơ sở dữ liệu MySQL.` | MySQL bị tắt trong lúc back-end đang chạy | Bật lại MySQL trong Laragon rồi tải lại trang |
| Bấm lưu / xóa thì báo `Phiên làm việc hết hạn. Hãy tải lại trang.` | Front-end vừa khởi động lại mà chưa đặt `SECRET_KEY` | Tải lại trang (F5). Đặt `SECRET_KEY` cố định trong `frontend\.env` để không gặp lại |
| Sửa một bản ghi cũ thì không lưu được, báo `Mã SV chỉ gồm chữ cái không dấu và chữ số…` hoặc `Email không đúng định dạng…` | Bản ghi được nhập từ trước khi có [quy tắc nhập liệu](#quy-tắc-nhập-liệu) hiện tại | Sửa các ô được nêu trong thông báo cho đúng quy tắc rồi lưu lại |
| Trang hiện `Lỗi 404 · Không tìm thấy trang hoặc bản ghi.` | Mở địa chỉ không có, hoặc bản ghi đã bị xóa | Bấm **Về trang chính** |
| Báo `Thiếu hoặc sai API key.` | `API_TOKEN` ở hai app khác nhau | Đặt cùng một giá trị trong `backend\.env` và `frontend\.env`, rồi khởi động lại cả hai. Docker dùng một `API_TOKEN` chung từ `.env` gốc nên không gặp lỗi này |
| Docker: `docker compose logs backend` báo `Không kết nối được MySQL tại mysql:3306 … Access denied for user 'root'…` | Đã đổi `MYSQL_ROOT_PASSWORD` trong `.env` gốc sau khi volume `mysql_data` được tạo; MySQL vẫn giữ mật khẩu cũ | Đặt lại mật khẩu cũ, hoặc `docker compose down -v` (mất dữ liệu trong Docker) rồi `docker compose up -d` |
| Biểu đồ báo `Không tải được thư viện biểu đồ…` | Không có Internet (Chart.js tải từ CDN) | Kết nối mạng rồi tải lại trang. Các chức năng khác vẫn dùng được |
| Đã sửa code / template nhưng trang vẫn như cũ | App chưa được chạy lại sau khi sửa | Dừng app (Ctrl+C) rồi chạy lại. Docker thì chạy `docker compose up --build -d` |
| Chạy app báo `Cổng 5000 đang được dùng…` (hoặc `5001`) | Một bản `app.py` vẫn đang chạy ở cửa sổ khác, hoặc container của Docker đang dùng cổng đó. App dừng ngay, không đụng tới database | Tắt bản đang chạy (Ctrl+C ở cửa sổ cũ, hoặc `docker compose down`). Không tìm thấy cửa sổ: `Get-NetTCPConnection -LocalPort 5000,5001 -State Listen` để xem process, rồi `Stop-Process -Id <OwningProcess>` |
| `py -m venv .venv` báo *Unable to copy … venvlauncher.exe* | `.venv` vẫn còn, và `python.exe` bên trong đang bị VS Code hoặc một terminal khác dùng | Đóng chương trình đó, xóa `.venv` rồi tạo lại |
| Kích hoạt venv thì PowerShell báo *running scripts is disabled on this system* | Chính sách chạy script của PowerShell | Chạy `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` rồi kích hoạt lại (chỉ áp dụng cho cửa sổ hiện tại) |

## Tài liệu đặc tả
Thư mục [specs/](specs/README.md) mô tả hệ thống theo mã nguồn hiện tại: yêu cầu chức năng và quy tắc nghiệp vụ, lược đồ cơ sở dữ liệu, API, giao diện, cấu hình triển khai, cùng các hạn chế và lỗi đã khắc phục.