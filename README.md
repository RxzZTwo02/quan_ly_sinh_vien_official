# Website quản lý sinh viên

Website một trang để quản lý sinh viên, môn học, bảng điểm và học phí, kèm dashboard gồm 4 thẻ số liệu và 3 biểu đồ thống kê. Chương trình có hai ứng dụng Flask: front-end (giao diện, cổng 5000) gọi sang back-end (REST API, cổng 5001), còn back-end lưu dữ liệu vào MySQL. Có hai cách chạy: trực tiếp bằng Python với MySQL của Laragon, hoặc bằng Docker.

Mã nguồn: https://github.com/RxzZTwo02/quan_ly_sinh_vien_official

## Mục lục
- [Tính năng](#tính-năng)
  - [Cách thao tác](#cách-thao-tác)
  - [Quy tắc nhập liệu](#quy-tắc-nhập-liệu)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Lấy mã nguồn về máy](#lấy-mã-nguồn-về-máy)
- [Chạy trực tiếp với Laragon](#chạy-trực-tiếp-với-laragon)
- [Chạy bằng Docker](#chạy-bằng-docker)
- [Dữ liệu mẫu (seed)](#dữ-liệu-mẫu-seed)

## Tính năng
| Mục | Thao tác | Ghi chú |
|---|---|---|
| Sinh viên | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã, họ tên hoặc lớp. Tìm kiếm chỉ lọc bảng sinh viên; ô chọn sinh viên ở Bảng điểm và Học phí vẫn đủ danh sách. Xóa sinh viên thì xóa kèm điểm và học phí của sinh viên đó. |
| Môn học | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã hoặc tên môn. Xóa môn thì xóa kèm các bản ghi điểm của môn; hộp xác nhận báo trước số bản ghi sẽ mất. |
| Bảng điểm | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã SV, họ tên, môn học hoặc học kỳ. Điểm tổng kết tự tính: 10% chuyên cần + 30% giữa kỳ + 60% cuối kỳ, làm tròn 2 chữ số. Xếp loại Giỏi (≥ 8), Khá (≥ 6,5), Trung bình (≥ 5), còn lại là Cần cố gắng, tính trên đúng số đã làm tròn. |
| Học phí | Thêm, sửa, xóa, tìm kiếm | Tìm theo mã SV, họ tên hoặc học kỳ. Tự tính số còn nợ và trạng thái *Đã hoàn thành* / *Còn nợ*. |
| Dashboard | Xem | 4 thẻ số liệu (tổng sinh viên, môn học, bản ghi điểm, học phí còn nợ) và 3 biểu đồ (tình hình học phí, phân loại kết quả học tập, sinh viên theo lớp). Biểu đồ phân loại luôn đủ 4 xếp loại, mỗi xếp loại một màu cố định. |

Bảng, thẻ số liệu và biểu đồ cập nhật tại chỗ sau mỗi thao tác, trang không tải lại và vị trí cuộn được giữ nguyên. Thông báo do chương trình tạo ra, hiện một lần ở đầu màn hình; nhấn F5 thì không hiện lại. Họ tên, lớp, email hay tên môn dài sẽ tự xuống dòng nên bảng không tràn ra ngoài màn hình.

Biểu đồ dùng Chart.js tải từ CDN, nên máy không có Internet thì không thấy biểu đồ. Các phần khác vẫn dùng được.

### Cách thao tác
- **Chọn dòng**: nhấp chuột phải vào một dòng trong bảng. Dòng được tô vàng, và hai nút **Sửa** (xanh lá), **Xóa** (đỏ) ở hàng nút của form cùng mục sáng lên. Nhấp chuột phải lần nữa để bỏ chọn. Khi chưa chọn dòng nào, hai nút này màu đen và không bấm được. Dùng bàn phím thì Tab tới dòng rồi bấm phím Menu (hoặc Shift+F10).
- **Sửa**: chọn dòng rồi bấm **Sửa**. Dữ liệu được đưa lên form, dòng đó lên đầu bảng và có vạch cam bên trái. Nút lưu đổi thành **Lưu thay đổi**. Bấm **Hủy** để bỏ các thay đổi chưa lưu và thoát chế độ sửa; lưu xong hoặc hủy thì dòng về lại vị trí cũ.
- **Xóa**: chọn dòng rồi bấm **Xóa**. Chương trình mở hộp thoại nêu bản ghi sẽ bị xóa và dữ liệu bị xóa theo (nếu có). Bấm **Xóa** để xóa, **Hủy** để thôi.
- **Làm mới** (khi đang thêm mới): làm trống mọi ô của form.
- **Tìm kiếm**: gõ một phần từ khóa, không phân biệt hoa thường. Kết quả được giữ khi bấm Sửa, Hủy, lưu, xóa hay tìm ở bảng khác. Nút **Tất cả** cạnh ô tìm kiếm đưa bảng về danh sách đầy đủ.
- **Học kỳ**: chọn trong danh sách sổ xuống, từ `HK2-2026` xuống `HK1-2024`. Bảng điểm và bảng học phí xếp học kỳ mới nhất lên đầu.
- **Điểm và học phí không trùng**: một sinh viên chỉ có một bản ghi điểm cho mỗi môn trong một học kỳ, và một bản ghi học phí cho mỗi học kỳ. Thêm trùng thì chương trình báo lỗi ngay tại ô Học kỳ và không ghi đè bản ghi cũ. Muốn đổi điểm hay học phí đã có thì dùng **Sửa**.
- **Nhập sai**: thông báo đỏ ở đầu màn hình nêu từng ô sai và sai thế nào, ví dụ "Thông tin sinh viên chưa hợp lệ: Họ tên không được để trống; Lớp tối đa 50 ký tự (đang có 51).". Trùng mã sinh viên hoặc mã môn cũng báo ở đây, ví dụ "Mã sinh viên SV001 đã tồn tại.". Form giữ nguyên dữ liệu để sửa lại.
- **Dữ liệu đang nhập dở**: bấm menu (Sinh viên, Môn học, Bảng điểm, Học phí) chỉ cuộn trang, dữ liệu đang gõ vẫn còn. Nếu đang nhập dở mà bấm Sửa, Tất cả, tìm kiếm, xóa, lưu ở mục khác hay nhấn Back, chương trình hỏi trước, với ba lựa chọn:
  - **Lưu rồi tiếp tục**: nếu chưa nhập đủ thì chỉ ra ô còn thiếu và dừng lại.
  - **Không lưu**: bỏ dữ liệu đang nhập rồi làm tiếp.
  - **Ở lại nhập tiếp**: quay về ô đang nhập.

  Đang sửa mà bấm **Sửa** bản ghi khác thì chương trình luôn hỏi "Chưa hoàn tất sửa thông tin", kể cả khi chưa đổi gì. Nhấn F5 hoặc đóng tab khi đang nhập dở thì trình duyệt hỏi "Rời khỏi trang?".
- **Trình duyệt tắt JavaScript**: vẫn dùng được, nhưng trang tải lại sau mỗi thao tác, nút Sửa / Xóa nằm ở cột **Thao tác** trên từng dòng, và nút Xóa xóa ngay mà không hỏi.

### Quy tắc nhập liệu
Trình duyệt báo lỗi ngay trên ô nhập bằng bong bóng tiếng Việt (ví dụ "Cuối kỳ phải nhỏ hơn hoặc bằng 10."), dù trình duyệt dùng ngôn ngữ nào. Back-end kiểm tra lại các quy tắc này, kể cả khi có người gửi thẳng tới API. Khoảng trắng ở đầu và cuối được tự cắt bỏ.

| Ô | Quy tắc | Ví dụ hợp lệ | Bị từ chối |
|---|---|---|---|
| Mã SV, Mã môn | Tối đa 20 ký tự, chỉ chữ cái không dấu và chữ số, tự chuyển in hoa, không trùng | `SV001`, `int1001` → `INT1001` | `-1`, `QA 013`, `QA/014`, `SVĐ1` |
| Họ tên | Tối đa 100 ký tự, bắt đầu bằng chữ cái; chỉ chữ cái (có dấu), khoảng trắng, `'` `.` `-` | `Nguyễn Văn An`, `O'Neil` | `12345 !@#$%`, `An1`, tên có xuống dòng |
| Lớp | Tối đa 50 ký tự, bắt đầu bằng chữ hoặc số; chỉ chữ, số, khoảng trắng, `-` `_` `.` | `CNTT1`, `K65-CNTT` | `-A`, `A/B` |
| Email | Tối đa 120 ký tự, dạng `tên@miền.đuôi`, không khoảng trắng | `an@example.com` | `@`, `a@`, `a@b`, `qa mail @ x y` |
| Tên môn | Tối đa 120 ký tự, không giới hạn ký tự | `Lập trình C++` | *(để trống)* |
| Số tín chỉ | Số nguyên từ 1 đến 10 | `3` | `0`, `11`, `2.5` |
| Chuyên cần, Giữa kỳ, Cuối kỳ | Số từ 0 đến 10, tối đa 1 chữ số thập phân | `8.5` | `-1`, `11`, `8.25` |
| Học kỳ | Chọn trong danh sách `HK1` / `HK2` của năm 2024 đến 2026 | `HK1-2026`, `HK2-2024` | `HK3-2026`, `HK1-2023`, *(để trống)* |
| Học phí phải đóng, Đã đóng | Số từ 0, bước 1.000 đ; phải đóng ≥ đã đóng | `8000000` / `5000000` | `1500`; phải đóng `1000000`, đã đóng `2000000` |
| Ngày đóng học phí | Bắt buộc, ngày có thật | `2026-02-28` | *(để trống)*, `2026-02-30` |

Bản ghi lưu từ trước khi có các quy tắc này vẫn hiển thị bình thường, nhưng muốn sửa thì phải chỉnh các ô cho đúng quy tắc mới lưu được.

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
│   ├── api_client.py           # gọi back-end bằng requests; in log mỗi lời gọi khi LOG_API=yes
│   ├── requirements.txt        # Flask, waitress, requests, python-dotenv
│   ├── .env.example            # mẫu cấu hình khi chạy trực tiếp
│   ├── .gitignore              # bỏ qua .venv, __pycache__, .env
│   ├── .dockerignore           # file không chép vào image
│   └── Dockerfile              # image front-end, chạy bằng user appuser
├── compose.yaml                # chạy mysql + backend + frontend bằng Docker
├── .env.example                # mẫu .env cho Docker (sao chép thành .env nếu cần đổi)
├── .gitignore                  # bỏ qua file .env và thư mục specs ở thư mục gốc
└── README.md                   # tài liệu này
```

## Lấy mã nguồn về máy
Mã nguồn nằm trên GitHub. Clone về máy thì có toàn bộ mã nguồn và lịch sử commit, giống hệt repo trên GitHub.

### Phần mềm cần cài
| Phần mềm | Dùng để | Kiểm tra sau khi cài |
|---|---|---|
| [Git for Windows](https://git-scm.com/download/win) | Clone mã nguồn, cập nhật bản mới | `git --version` |
| [Python 3.12+](https://www.python.org/downloads/) | Chạy back-end và front-end | `py --version` |
| [Laragon](https://laragon.org/download/) | Cung cấp MySQL 8 khi chạy trực tiếp | Mở Laragon, bấm **Start All** |
| [Docker Desktop](https://www.docker.com/products/docker-desktop/) *(tùy chọn)* | Chạy bằng Docker, thay cho Python và Laragon | `docker compose version` |

### Clone kèm đầy đủ lịch sử commit
Mở PowerShell tại thư mục muốn đặt dự án, rồi chạy:
```powershell
cd D:\                                                                  # thư mục chứa dự án, đổi tùy ý
git clone https://github.com/RxzZTwo02/quan_ly_sinh_vien_official.git    # tải mã nguồn + toàn bộ commit
cd quan_ly_sinh_vien_official                                           # thư mục gốc của dự án
```
`git clone` không kèm tùy chọn nào sẽ tải toàn bộ lịch sử commit và checkout nhánh `main`. Thư mục `quan_ly_sinh_vien_official` vừa tạo là *thư mục gốc của dự án* nhắc tới ở các phần sau.

Clone bằng VS Code cũng được: nhấn **Ctrl+Shift+P**, chọn *Git: Clone*, dán địa chỉ repo.

Hai cách sau không tải đủ lịch sử:

| Cách | Kết quả | Khắc phục |
|---|---|---|
| Trên GitHub bấm **Code** → **Download ZIP** | Chỉ có file của commit mới nhất, không có thư mục `.git`, nên không xem được lịch sử và không `git pull` được | Xóa thư mục đó và clone lại bằng lệnh trên |
| `git clone --depth 1 …` (shallow clone) | Chỉ có commit mới nhất | Chạy `git fetch --unshallow` trong thư mục dự án để tải phần lịch sử còn thiếu |

### Kiểm tra đã có đủ lịch sử
Chạy trong thư mục gốc của dự án:
```powershell
git rev-parse --is-shallow-repository   # false = có đầy đủ lịch sử
git rev-list --count HEAD               # tổng số commit, khớp số "commits" trên trang GitHub
git log --oneline                       # danh sách commit, mới nhất ở trên (nhấn q để thoát)
```

### Cập nhật bản mới nhất
Khi repo trên GitHub có commit mới, chạy trong thư mục gốc của dự án:
```powershell
git pull        # tải các commit mới và cập nhật nhánh main
```
`git pull` in ra danh sách file thay đổi. Dựa vào đó:
- Nếu `requirements.txt` thay đổi, chạy lại lệnh `pip install -r requirements.txt` của app đó ([Bước 3](#bước-3-tạo-môi-trường-ảo-venv-và-cài-thư-viện-chỉ-làm-lần-đầu)).
- Nếu `backend/sql/schema.sql` thay đổi, database đã có không tự cập nhật theo vì chương trình không có migration. Hãy [quay về trạng thái gốc](#quay-về-trạng-thái-gốc), hoặc tự sửa bảng trong phpMyAdmin.
- Lần nào cũng phải dừng rồi chạy lại cả hai app. Với Docker, chạy `docker compose up --build -d`.

Dữ liệu đang có trong database không bị ảnh hưởng, vì dữ liệu mẫu chỉ nạp khi database rỗng.

Nếu đã sửa file trong máy và `git pull` báo *Your local changes … would be overwritten*:
1. `git stash` để cất tạm thay đổi;
2. `git pull`;
3. `git stash pop` để lấy lại thay đổi đã cất.

## Chạy trực tiếp với Laragon
Cần đã [lấy mã nguồn về máy](#lấy-mã-nguồn-về-máy) và cài Python 3.12+, Laragon (có sẵn MySQL 8). Các lệnh dưới đây dùng PowerShell và chạy từ thư mục gốc của dự án (thư mục chứa `compose.yaml`).

### Bước 1: Kiểm tra Python
```powershell
py --version    # phiên bản Python mặc định, cần 3.12 trở lên
py -0           # liệt kê các phiên bản Python đã cài
```
Nếu máy có nhiều phiên bản và muốn dùng đúng bản giống Docker (image `python:3.14-slim`), thay `py` bằng `py -3.14` ở bước tạo venv.

### Bước 2: Bật MySQL
Mở Laragon, bấm **Start All** (hoặc chỉ bật MySQL). Laragon mặc định dùng tài khoản `root`, mật khẩu rỗng, cổng 3306. Chương trình dùng sẵn các giá trị này nên không cần tạo file `.env`.

Database `qlsv`, các bảng và dữ liệu mẫu do back-end tự tạo. Nếu không muốn có dữ liệu mẫu, đọc [Dữ liệu mẫu (seed)](#dữ-liệu-mẫu-seed) trước khi chạy back-end lần đầu.

### Bước 3: Tạo môi trường ảo (venv) và cài thư viện (chỉ làm lần đầu)
Back-end và front-end dùng thư viện khác nhau, nên mỗi app có một `.venv` riêng trong thư mục của nó.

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
Cần hai cửa sổ terminal chạy song song, khởi động theo thứ tự MySQL, back-end, rồi front-end.

Terminal 1, chạy back-end:
```powershell
cd backend
.\.venv\Scripts\python.exe app.py
```
Lần chạy đầu, khi database `qlsv` còn rỗng, màn hình in ra:
```
Database 'qlsv' đang trống, đang nạp dữ liệu mẫu từ seed.sql...
Đã nạp dữ liệu mẫu: 10 sinh viên, 5 môn học, 18 bản ghi điểm, 10 bản ghi học phí. (Không muốn dữ liệu mẫu: đặt SEED_DATA=no, xem README.)
Back-end API: http://127.0.0.1:5001  (MySQL root@127.0.0.1:3306/qlsv)
```
Từ lần sau, khi database đã có dữ liệu, dòng đầu đổi thành `Dùng dữ liệu hiện có trong database 'qlsv' (… sinh viên), không nạp dữ liệu mẫu.`

Nếu không kết nối được MySQL, back-end dừng ngay và in hướng dẫn bật Laragon.

Muốn ghi log ra file thì chạy `.\.venv\Scripts\python.exe app.py > log.txt 2>&1`. Tiếng Việt được ghi đúng dạng UTF-8.

Terminal 2, chạy front-end:
```powershell
cd frontend
.\.venv\Scripts\python.exe app.py
```
Chạy được thì màn hình in ra:
```
Front-end: http://127.0.0.1:5000  (back-end: http://127.0.0.1:5001)
```
Mở trình duyệt tại **http://127.0.0.1:5000**.

Front-end lấy dữ liệu từ back-end ngay trên máy chủ, rồi gửi cho trình duyệt trang HTML đã điền sẵn dữ liệu. Vì vậy tab Network (F12) của trình duyệt chỉ thấy trang HTML, không thấy JSON. Muốn xem front-end gọi back-end những gì, sao chép `frontend\.env.example` thành `frontend\.env` (nếu chưa có), đặt `LOG_API=yes` rồi chạy lại front-end. Mỗi lời gọi in một dòng:
```
19:28:53  GET /api/students {'q': 'Nguyễn'} → 200, 1 bản ghi (9 ms)
19:28:53  GET /api/stats → 200 (31 ms)
19:28:53  POST /api/students {'student_code': 'SV001', 'full_name': 'Thử Trùng Mã', ...} → 409, Mã sinh viên SV001 đã tồn tại. (27 ms)
19:29:04  GET /api/students → lỗi kết nối (ConnectionError) (2038 ms)
```
Chỉ nên bật khi cần xem, vì log in cả dữ liệu gửi đi (họ tên, email, số tiền học phí) và mỗi lần tải trang đã có 5 dòng. Vì vậy mặc định là `LOG_API=no`. Ngoài `yes` còn nhận `y`, `true`, `1`, `on` (không phân biệt hoa thường); giá trị khác coi như tắt.

Nhấn **Ctrl+C** trong từng terminal để dừng chương trình. App không tự nạp lại khi sửa mã nguồn (`.py`, `templates/index.html`), nên sửa xong phải dừng rồi chạy lại app đó.

### Bước 5: Kiểm tra
Mở terminal thứ ba trong khi hai app đang chạy:
```powershell
Invoke-RestMethod http://127.0.0.1:5001/api/health            # back-end  → status: ok, database: ok
Invoke-RestMethod http://127.0.0.1:5000/health                # front-end → frontend: ok, backend: {...}
(Invoke-RestMethod http://127.0.0.1:5001/api/students).Count  # số sinh viên (10 với dữ liệu mẫu)
```

Có thể mở thẳng địa chỉ API trong trình duyệt để xem dữ liệu JSON, ví dụ http://127.0.0.1:5001/api/students hoặc http://127.0.0.1:5001/api/stats. Muốn xem trong MySQL thì dùng HeidiSQL hoặc phpMyAdmin của Laragon, mở database `qlsv`.

### Mẹo: kích hoạt venv để gõ lệnh ngắn hơn
Kích hoạt venv thì gõ `python` / `pip` thay cho `.\.venv\Scripts\python.exe`:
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

Nếu PowerShell báo *running scripts is disabled on this system*, chạy `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` rồi kích hoạt lại. Lệnh này chỉ áp dụng cho cửa sổ hiện tại.

### Xóa và tạo lại venv
Dùng khi muốn cài lại từ đầu, ví dụ khi đổi phiên bản Python hoặc thư viện bị lỗi. Trước khi xóa, dừng hai app (Ctrl+C) và đóng các terminal đang kích hoạt venv:
```powershell
Remove-Item -Recurse -Force backend\.venv, frontend\.venv
```
Sau đó làm lại [Bước 3](#bước-3-tạo-môi-trường-ảo-venv-và-cài-thư-viện-chỉ-làm-lần-đầu).

## Chạy bằng Docker
Cần đã [lấy mã nguồn về máy](#lấy-mã-nguồn-về-máy) và cài Docker Desktop (đang chạy). Không cần cài Python hay Laragon. Các lệnh chạy từ thư mục gốc của dự án:
```powershell
docker compose up --build -d             # build image và chạy nền
docker compose ps                        # trạng thái 3 service
docker compose logs -f backend frontend  # xem log
docker compose down                      # dừng, GIỮ dữ liệu
docker compose down -v                   # dừng và XÓA dữ liệu (volume mysql_data)
```
Mở **http://localhost:5000**.

- Có 3 service: `mysql` (image `mysql:8.4`), `backend` và `frontend`.
- Chỉ front-end mở cổng ra máy (`127.0.0.1:5000`). MySQL và back-end chỉ truy cập được bên trong Docker, nên không xung đột với MySQL cổng 3306 của Laragon. Tuy vậy đừng chạy cùng lúc với front-end chạy trực tiếp, vì cả hai đều dùng cổng 5000.
- `backend` và `frontend` chạy bằng user `appuser` (UID 1000) chứ không phải root. `compose.yaml` còn bỏ mọi capability (`cap_drop: ALL`) và chặn nâng quyền (`no-new-privileges`). Kiểm tra bằng `docker compose exec backend id`, kết quả là `uid=1000(appuser)`.
- Trong Docker, front-end chờ back-end trả lời tối đa 10 giây (`API_TIMEOUT: 10` trong `compose.yaml`), thay vì 5 giây như khi chạy trực tiếp.
- `compose.yaml` đặt `TZ: Asia/Ho_Chi_Minh` cho front-end để giờ ở đầu mỗi dòng log `LOG_API` là giờ Việt Nam. Không đặt thì container dùng giờ UTC, chậm 7 tiếng so với đồng hồ máy. `TZ` chỉ ảnh hưởng giờ trong log: chương trình không dùng giờ hiện tại để tính hay kiểm tra dữ liệu, nên back-end và MySQL không cần biến này.
- Database trong Docker là database riêng, nằm trong volume `mysql_data`, không dùng chung với `qlsv` của Laragon nên phpMyAdmin của Laragon không thấy nó. Lần đầu chạy, MySQL tạo database `qlsv` rỗng, rồi back-end tạo bảng và nạp dữ liệu mẫu. Xem dữ liệu bằng `docker compose exec mysql mysql -uroot -p qlsv`.
- Muốn chạy hay khởi động lại một service thì vẫn dùng `docker compose`, ví dụ `docker compose up -d backend` hoặc `docker compose restart frontend`. Compose tự bật các service theo thứ tự mysql, backend, frontend, và backend chỉ khởi động khi MySQL đã nhận kết nối. Đừng dùng `docker run`, vì lệnh đó không đọc `compose.yaml` hay `.env` nên các container không nhận được cấu hình và không gọi được nhau.

### File `.env` cho Docker
Compose đọc file `.env` ở thư mục gốc (cạnh `compose.yaml`), không đọc `backend\.env` hay `frontend\.env`. File này không bắt buộc: thiếu biến nào thì compose dùng giá trị mặc định ghi trong `compose.yaml`.

Muốn đổi cấu hình thì sao chép `.env.example` ở thư mục gốc thành `.env` rồi sửa:

| Biến | Mặc định khi không đặt | Ghi chú |
|---|---|---|
| `MYSQL_ROOT_PASSWORD` | `qlsv_root` | Mật khẩu root của MySQL. Chỉ có tác dụng khi volume `mysql_data` được tạo lần đầu; đổi sau đó thì phải `docker compose down -v` (mất dữ liệu trong Docker) rồi `up` lại, nếu không back-end sẽ báo sai mật khẩu |
| `SECRET_KEY` | *(rỗng)* | Rỗng thì front-end sinh khóa mới mỗi lần container khởi động, nên trang đang mở sẽ báo "Phiên làm việc hết hạn" sau mỗi lần restart. Nên đặt cố định |
| `API_TOKEN` | *(rỗng)* | Compose truyền cùng giá trị cho back-end và front-end. Rỗng thì back-end không kiểm tra API key |
| `SEED_DATA` | `yes` | Database rỗng thì nạp dữ liệu mẫu |
| `LOG_API` | `no` | `yes` thì front-end in một dòng log cho mỗi lần gọi back-end, xem bằng `docker compose logs -f frontend` (giống [khi chạy trực tiếp](#bước-4-chạy-chương-trình)). Docker lưu log của container trên đĩa cho tới khi container bị xóa, nên xem xong thì đặt lại `no` |

Sửa `.env` xong thì chạy `docker compose up -d` để compose tạo lại các container bị ảnh hưởng. `docker compose restart` dùng lại container cũ nên vẫn giữ giá trị cũ.

### Sau khi sửa mã nguồn
Sửa mã nguồn hoặc `backend/sql/*.sql` thì phải chạy lại với `--build`, vì các file này được chép vào image.

## Dữ liệu mẫu (seed)
Không cần lệnh riêng. Mỗi lần khởi động, back-end tạo các bảng nếu chưa có (`backend/sql/schema.sql`), rồi kiểm tra dữ liệu trong database:

| Tình trạng database | `SEED_DATA=yes` (mặc định) | `SEED_DATA=no` |
|---|---|---|
| Rỗng: chưa tồn tại, chưa có bảng, hoặc cả 4 bảng đều chưa có dòng nào | Nạp dữ liệu mẫu từ `backend/sql/seed.sql` | Để trống |
| Đã có dữ liệu (dù chỉ 1 dòng ở bất kỳ bảng nào) | Giữ nguyên, không đọc `seed.sql` | Giữ nguyên |

Dữ liệu mẫu gồm 10 sinh viên (`SV001` đến `SV010`), 5 môn học, 18 bản ghi điểm và 10 bản ghi học phí.

Sau khi nạp, mọi thao tác thêm, sửa, xóa (trên giao diện hay trong phpMyAdmin / HeidiSQL) chỉ lưu vào MySQL, không ghi ngược vào file `.sql`, nên `seed.sql` luôn là bản gốc. Back-end đọc thẳng MySQL ở mỗi request, nên sửa dữ liệu trong phpMyAdmin xong chỉ cần tải lại trang.

### Không muốn dữ liệu mẫu
Làm trước khi chạy back-end lần đầu:
- Chạy trực tiếp: sao chép `backend\.env.example` thành `backend\.env`, rồi đặt `SEED_DATA=no`.
- Docker: sao chép `.env.example` ở thư mục gốc thành `.env`, rồi đặt `SEED_DATA=no`.

Nếu đã lỡ chạy, hãy [quay về trạng thái gốc](#quay-về-trạng-thái-gốc) với `SEED_DATA=no`.

> Với `SEED_DATA=yes`, nếu xóa hết dữ liệu (cả 4 bảng trống) rồi khởi động lại thì dữ liệu mẫu được nạp lại. Muốn dùng database trống thì đặt `SEED_DATA=no`.

### Quay về trạng thái gốc
**Cách này xóa toàn bộ dữ liệu đang có.** Muốn giữ lại thì vào phpMyAdmin, chọn `qlsv` → **Export** trước.

Sau khi làm lại, database có dữ liệu mẫu nếu `SEED_DATA=yes` (hoặc không có file `.env`), và trống nếu `SEED_DATA=no`.

Chạy trực tiếp với Laragon:
1. Dừng back-end (Ctrl+C). Nếu không dừng, back-end vẫn chạy nhưng mọi request sẽ lỗi cho tới khi khởi động lại.
2. Xóa database `qlsv`. Trong phpMyAdmin: chọn `qlsv` → tab **Operations** → **Drop the database (DROP)**.

   Hoặc dùng lệnh dưới đây. MySQL của Laragon thường không nằm trong PATH; đổi `mysql-8.4.3-winx64` cho đúng phiên bản trên máy:
   ```powershell
   & "C:\laragon\bin\mysql\mysql-8.4.3-winx64\bin\mysql.exe" -uroot -e "DROP DATABASE qlsv"
   ```
3. Chạy lại back-end. Database và các bảng được tạo lại, có hoặc không có dữ liệu mẫu tùy theo `SEED_DATA`.

Docker: chạy `docker compose down -v` rồi `docker compose up --build -d`.

### Thử dữ liệu mẫu mà không xóa database cũ
1. Sao chép `backend\.env.example` thành `backend\.env` (nếu chưa có), rồi đặt `DB_NAME=qlsv_demo`.
2. Chạy lại back-end. Back-end tạo database `qlsv_demo` mới, còn `qlsv` cũ vẫn giữ nguyên.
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
Đừng import `seed.sql` thủ công vào database đã có dữ liệu, vì id trùng sẽ báo lỗi. Muốn đổi dữ liệu mẫu thì sửa `backend/sql/seed.sql`, rồi [quay về trạng thái gốc](#quay-về-trạng-thái-gốc).

File này chạy trong một transaction, nên:
- chỉ được chứa lệnh `INSERT`;
- phải chèn bảng cha (`students`, `subjects`) trước bảng con (`grades`, `tuition`);
- không được có `CREATE`, `ALTER`, `DROP`, hay `START TRANSACTION`, `COMMIT`.

File xuất từ phpMyAdmin mặc định có các lệnh đó, nên đừng dùng thẳng file xuất để thay `seed.sql`.
