# 02. Yêu cầu chức năng

## 1. Sinh viên
- **Danh sách**: hiển thị danh sách sinh viên, mới nhất trước (sắp xếp `id` giảm dần).
- **Tìm kiếm**: tìm sinh viên theo từ khóa; khớp **một phần** trên mã SV, họ tên hoặc lớp. Từ khóa rỗng thì hiển thị tất cả. Mọi ký tự trong từ khóa, kể cả `%` và `_`, được tìm đúng như đã gõ (áp dụng cho cả ô tìm kiếm của Môn học, Bảng điểm, Học phí ở mục 6). Tìm kiếm chỉ lọc bảng sinh viên; ô chọn sinh viên ở form Bảng điểm và Học phí luôn có đủ sinh viên.
- **Thêm**: thêm sinh viên gồm mã SV, họ tên, lớp, email.
- **Sửa**: chọn dòng (xem "Chọn dòng" ở mục 6) rồi bấm **Sửa** đưa dữ liệu lên form, tiêu đề form đổi thành "Cập nhật sinh viên"; bấm **Hủy** để bỏ mọi thay đổi chưa lưu và thoát chế độ sửa, không hỏi lại (áp dụng cho nút Hủy ở cả 4 mục). Ở mọi mục, khi đang sửa thì dòng đang sửa trong bảng được tô vàng và nút lưu đổi thành **Lưu thay đổi**; form Môn học, Bảng điểm, Học phí còn hiện dòng nhắc "Đang sửa …".
- **Xóa**: chọn dòng rồi bấm **Xóa**, sau khi người dùng xác nhận; xóa kèm toàn bộ điểm và học phí của sinh viên đó. Ở cả 4 mục, việc xác nhận xóa dùng hộp thoại của chương trình (không dùng hộp "localhost:5000 says" của trình duyệt), nêu rõ bản ghi sẽ bị xóa, có hai nút **Xóa** / **Hủy**. Chi tiết: [05](05-giao-dien.md) mục 8.

**Quy tắc**
- Cả 4 trường bắt buộc; khoảng trắng đầu/cuối bị cắt bỏ.
- Mã SV tự chuyển thành **chữ in hoa**, tối đa 20 ký tự, **duy nhất**, và **chỉ gồm chữ cái không dấu và chữ số** (`A–Z`, `0–9`, ví dụ `SV001`): không có dấu `-`, khoảng trắng hay ký tự đặc biệt.
- Họ tên ≤ 100, lớp ≤ 50, email ≤ 120 ký tự; email phải đúng dạng `<tên>@<miền>.<đuôi>`, không có khoảng trắng và chỉ một dấu `@` (ví dụ `an@example.com`). Các giá trị như `@`, `a@`, `a@b`, `qa mail @ x y` bị từ chối, kể cả khi gửi thẳng tới API.
- **Họ tên** bắt đầu bằng chữ cái (kể cả chữ có dấu), sau đó chỉ gồm chữ cái, khoảng trắng và các dấu `'` `.` `-` (ví dụ `Nguyễn Văn An`, `O'Neil`); không có chữ số, ký hiệu, xuống dòng. **Lớp** bắt đầu bằng chữ hoặc số, sau đó chỉ gồm chữ, số, khoảng trắng và `-` `_` `.` (ví dụ `CNTT1`, `K65-CNTT`). Hai ô này được chuẩn hóa Unicode NFC trước khi kiểm tra và lưu.
- Trùng mã SV → báo lỗi "Mã sinh viên <mã> đã tồn tại." bằng thông báo đỏ ở đầu màn hình, form giữ nguyên dữ liệu đang nhập. Trùng mã môn (mục 2) báo cùng cách.
- Nhập sai thì thông báo nêu **rõ ô nào sai và sai thế nào**, liệt kê mọi ô sai trong một câu, ví dụ "Thông tin sinh viên chưa hợp lệ: Họ tên không được để trống; Lớp tối đa 50 ký tự (đang có 51)." Áp dụng cho Sinh viên và Môn học.

## 2. Môn học
- **Danh sách**: hiển thị danh mục môn học, sắp xếp theo tên môn.
- **Thêm**: thêm môn học gồm mã môn, tên môn, số tín chỉ (ô nhập hiện sẵn 0, phải nhập 1–10; API không gửi `credits` thì mặc định 3).
- **Sửa**: bấm **Sửa** đưa dữ liệu lên form (mã, tên, tín chỉ), bấm **Hủy** để thoát chế độ sửa.
- **Xóa**: xóa môn học sau khi người dùng xác nhận; hộp xác nhận báo số bản ghi điểm của môn sẽ bị xóa theo.

**Quy tắc**
- Mã môn in hoa, ≤ 20 ký tự, chỉ gồm chữ cái không dấu và chữ số (như mã SV, ví dụ `INT1001`), duy nhất (trùng → "Mã môn học <mã> đã tồn tại."); tên môn ≤ 120 ký tự. Nhập sai thì báo rõ ô nào sai, như ở Sinh viên.
- Số tín chỉ là số nguyên từ **1 đến 10**.
- Xóa môn học thì xóa kèm toàn bộ điểm của môn đó (cascade); thông báo kết quả nêu số bản ghi điểm đã xóa.

## 3. Bảng điểm
- **Danh sách**: hiển thị bảng điểm kèm mã SV, họ tên, môn, học kỳ, 3 điểm thành phần và điểm tổng kết. Sắp xếp: học kỳ mới nhất trước (năm giảm dần, HK2 trước HK1) → mã SV → tên môn.
- **Thêm**: thêm điểm cho một (sinh viên, môn học, học kỳ). Nếu bộ ba này đã có điểm thì **báo lỗi trùng** (xem quy tắc bên dưới), không ghi đè; muốn đổi điểm thì dùng Sửa.
- **Sửa**: bấm **Sửa** đưa sinh viên, môn, học kỳ và 3 điểm lên form; có thể đổi cả sinh viên / môn / học kỳ. Bấm **Hủy** để thoát.
- **Xóa**: xóa một bản ghi điểm sau khi người dùng xác nhận.

**Quy tắc**
- Điểm chuyên cần, giữa kỳ, cuối kỳ là số thực trong `[0, 10]`.
- **Học kỳ** bắt buộc, chọn trong danh sách cố định gồm HK1 và HK2 của 3 năm 2024–2026, theo thứ tự `HK2-2026`, `HK1-2026`, `HK2-2025`, `HK1-2025`, `HK2-2024`, `HK1-2024` (hằng `SEMESTERS` trong `backend/app.py` và `frontend/app.py`). Giao diện dùng ô chọn sổ xuống; back-end từ chối giá trị ngoài danh sách. Áp dụng cho cả Bảng điểm và Học phí.
- **Điểm tổng kết** = `chuyên cần × 0,1 + giữa kỳ × 0,3 + cuối kỳ × 0,6`, làm tròn 2 chữ số. Được tính khi truy vấn, không lưu trong DB.
- **Xếp loại** theo điểm tổng kết **đã làm tròn** (đúng số hiển thị trong bảng): Giỏi ≥ 8; Khá ≥ 6,5; Trung bình ≥ 5; còn lại là "Cần cố gắng".
- Sinh viên hoặc môn học không tồn tại → báo lỗi.
- Mỗi (sinh viên, môn học, học kỳ) có tối đa **một** bản ghi điểm; một sinh viên vẫn có điểm của nhiều môn trong cùng học kỳ. Khi **thêm** hoặc **sửa** thành bộ đã có → báo lỗi "Một sinh viên không thể có nhiều bảng điểm ở cùng một học kỳ." tại ô Học kỳ, không gộp hay ghi đè bản ghi kia.

## 4. Học phí
- **Danh sách**: hiển thị học phí gồm mã SV, họ tên, học kỳ, phải đóng, đã đóng, còn nợ, ngày đóng, trạng thái. Sắp xếp: học kỳ mới nhất trước → mã SV.
- **Thêm**: thêm học phí cho một (sinh viên, học kỳ); nếu đã có thì **báo lỗi trùng** (xem quy tắc bên dưới), không ghi đè.
- **Sửa**: bấm **Sửa** đưa toàn bộ thông tin lên form; bấm **Hủy** để thoát.
- **Xóa**: xóa một bản ghi học phí sau khi người dùng xác nhận.

**Quy tắc**
- Mỗi sinh viên có tối đa **một** bản ghi học phí cho mỗi học kỳ.
- `0 ≤ đã đóng ≤ phải đóng < 10¹³` (giới hạn của cột `DECIMAL(15,2)`); để trống "đã đóng" thì coi là 0. Hai ô mặc định là 0. Phải đóng < đã đóng → báo "Số tiền phải đóng bắt buộc phải lớn hơn hoặc bằng số tiền đã đóng." tại ô Học phí phải đóng.
- **Còn nợ** = `max(phải đóng − đã đóng, 0)`. Trạng thái "Đã hoàn thành" khi còn nợ = 0, ngược lại "Còn nợ".
- **Ngày đóng học phí** bắt buộc (để trống → "Phải nhập thời gian đã đóng học phí."), phải là ngày có thật theo ISO 8601, được lưu dạng `YYYY-MM-DD` (ví dụ `20261231` lưu thành `2026-12-31`; `2026-02-30` hay `31/12/2026` bị từ chối). Giao diện dùng ô chọn ngày. Cột trong DB vẫn tên `due_date`. Ghi chú ≤ 200 ký tự.
- Khi **thêm** hoặc **sửa** một bản ghi học phí thành (sinh viên, học kỳ) đã có bản ghi → báo lỗi "Một sinh viên không thể đóng nhiều học phí trong cùng một học kỳ." tại ô Học kỳ.

## 5. Dashboard
- **Thẻ KPI** (4 thẻ): tổng sinh viên, số môn học, số bản ghi điểm, tổng học phí còn nợ (VNĐ).
- **Biểu đồ cột "Tình hình học phí"**: tổng phải đóng / đã đóng / còn nợ.
- **Biểu đồ vành khuyên "Phân loại kết quả học tập"**: số bản ghi điểm theo xếp loại (mục 3). Luôn đủ 4 xếp loại theo thứ tự cố định Giỏi → Khá → Trung bình → Cần cố gắng (kể cả xếp loại có 0 bản ghi), nên mỗi xếp loại giữ một màu cố định.
- **Biểu đồ cột ngang "Sinh viên theo lớp"**: tối đa 8 lớp đông nhất.
- **Khi thiếu dữ liệu**: chưa có dữ liệu thì biểu đồ hiện nhãn "Chưa có dữ liệu"; không tải được Chart.js thì hiện thông báo kiểm tra Internet.

## 6. Hệ thống
- **Thông báo**: sau mỗi thao tác ghi, hiển thị thông báo thành công (xanh) hoặc lỗi (đỏ) nổi ở đầu màn hình, nhìn thấy được dù đang cuộn ở bất kỳ đâu. Thông báo thành công tự ẩn sau 4 giây; thông báo lỗi giữ lại tới khi người dùng bấm ×.
- **Health**: endpoint health cho cả back-end (`/api/health`) và front-end (`/health`).
- **Khởi tạo database**: khi khởi động, tự tạo database và bảng từ `schema.sql` nếu chưa có. Nếu database rỗng (cả 4 bảng chưa có dòng nào) và `SEED_DATA=yes` (mặc định) thì nạp dữ liệu mẫu từ `seed.sql`; `SEED_DATA=no` thì để trống. Database đã có dữ liệu thì không bị thay đổi và không đọc `seed.sql`.
- **Không tải lại trang**: thêm / sửa / xóa / tìm kiếm chỉ cập nhật các vùng dữ liệu (thẻ KPI, bảng, ô chọn) và biểu đồ; vị trí cuộn được giữ nguyên. Khi thao tác bị lỗi, form giữ nguyên dữ liệu đã nhập để sửa lại. Bấm menu (Sinh viên, Môn học, Bảng điểm, Học phí) chỉ cuộn trang, không làm mất dữ liệu đang nhập.
- **Hỏi lưu dữ liệu đang nhập dở**: khi đang nhập dở ở một form mà người dùng làm thao tác khác (Sửa / Tất cả, tìm kiếm, xóa, lưu form khác, Hủy ở form khác, Back / Forward), hỏi trước khi làm: **Lưu rồi tiếp tục** / **Không lưu** / **Ở lại nhập tiếp**. Chọn lưu mà dữ liệu chưa đủ hoặc bị từ chối thì dừng lại, chỉ ra chỗ cần sửa và giữ nguyên dữ liệu. Riêng nút **Hủy** của chính form đang sửa thì không hỏi về form đó (mục 1, "Sửa"); chỉ hỏi nếu form ở mục khác đang nhập dở. F5 hoặc đóng tab khi đang nhập dở thì trình duyệt hỏi "Rời khỏi trang?". Khi thêm mới, ô để trống không tính là đang nhập dở. Chi tiết: [05](05-giao-dien.md) mục 7.
- **Làm mới**: mỗi form (Sinh viên, Môn học, Bảng điểm, Học phí) có nút **Làm mới** khi **thêm mới**: làm trống mọi ô đã nhập (kể cả ô có giá trị mặc định và ô chọn) trước khi lưu thành dữ liệu chính thức, không hỏi lại. Khi **đang sửa**, nút Làm mới bị ẩn; nhóm nút bên trái chỉ còn **Lưu thay đổi** và **Hủy** (Hủy thoát chế độ sửa), Sửa / Xóa bên phải vẫn giữ. Khác với **Tất cả** (chỉ bỏ kết quả tìm kiếm của bảng).
- **Chọn dòng**: bảng của 4 mục không có cột Thao tác. Nút **Sửa** (xanh lá) và **Xóa** (đỏ) nằm cùng hàng nút của form; khi chưa chọn dòng nào thì màu đen và bị vô hiệu. Nhấp chuột phải vào một dòng để chọn (dòng tô vàng, hai nút sáng lên); nhấp chuột phải lần nữa để bỏ chọn, dòng trở về như ban đầu. Mỗi mục chọn riêng một dòng; dòng đang sửa không chọn được. Áp dụng cho Sửa / Xóa ở cả 4 mục. Chi tiết: [05](05-giao-dien.md) mục 3.
- **Sửa bản ghi khác khi đang sửa**: đang sửa mà bấm **Sửa** bản ghi khác (cùng mục hay mục khác) thì luôn hỏi trước, **kể cả khi chưa đổi gì**. Các thao tác khác làm thay trang (xóa, lưu mục khác, tìm kiếm, Tất cả, Back / Forward) chỉ hỏi khi form đang sửa đã có thay đổi (xem "Hỏi lưu dữ liệu đang nhập dở"); chưa đổi gì thì thoát chế độ sửa mà không hỏi ([07](07-han-che.md) mục 1). Hộp thoại "Chưa hoàn tất sửa thông tin" nêu mục và bản ghi đang sửa (ví dụ "Sinh viên (đang sửa SV005 — Hoàng Minh Đức): chưa thay đổi gì"), với 3 lựa chọn như trên. Chưa đổi gì mà chọn **Lưu rồi tiếp tục** thì không gửi lưu lại, chỉ chuyển sang bản ghi mới. Áp dụng cho cả 4 mục. Chi tiết: [05](05-giao-dien.md) mục 7.
- **Tìm kiếm ở các mục khác**: Môn học, Bảng điểm, Học phí cũng có ô tìm kiếm + nút **Tất cả** như bảng sinh viên (mục 1), khớp **một phần**: Môn học theo mã hoặc tên môn; Bảng điểm theo mã SV, họ tên, mã / tên môn hoặc học kỳ; Học phí theo mã SV, họ tên hoặc học kỳ. Tìm kiếm chỉ lọc bảng của mục đó: ô chọn môn học ở form Bảng điểm luôn đủ danh sách, và hộp xác nhận xóa môn vẫn đếm đủ số bản ghi điểm của môn. Không có kết quả thì bảng ghi "Không có … phù hợp."
- **Giữ kết quả tìm kiếm**: kết quả tìm kiếm của mỗi bảng được **giữ nguyên** cho đến khi bấm nút **Tất cả** của chính bảng đó: bấm Sửa, Hủy, lưu, xóa (ở bất kỳ mục nào) hay tìm kiếm ở bảng khác đều không làm bảng quay về danh sách đầy đủ. Vì vậy sau khi tìm và bấm Sửa, bản ghi đang sửa vẫn nằm trong danh sách kết quả, được tô vàng. Lưu thay đổi xong mà bản ghi không còn khớp từ khóa thì nó rời khỏi danh sách kết quả.
- **Dòng đang sửa lên đầu bảng**: bấm **Sửa** ở bất kỳ mục nào thì dòng đang sửa được đưa lên **đầu bảng** (đầu danh sách kết quả nếu đang tìm kiếm) và tô vàng; các dòng khác giữ thứ tự cũ. Lưu thay đổi thành công hoặc bấm **Hủy** thì dòng về lại vị trí và trạng thái ban đầu theo thứ tự sắp xếp của bảng (xem "Danh sách" ở mục 1–4). Ô chọn sinh viên / môn học ở các form không bị đổi thứ tự.

## 7. Yêu cầu phi chức năng
- **Tiếng Việt**: toàn bộ văn bản, dữ liệu dùng tiếng Việt có dấu (UTF-8 / `utf8mb4`), kể cả trang lỗi 400 / 404 / 405 / 500 của front-end.
- **CSRF**: mọi form POST được bảo vệ bằng CSRF token.
- **Chống SQL injection**: mọi truy vấn SQL dùng tham số hóa.
- **Transaction**: mỗi request ghi chạy trong một transaction; lỗi thì rollback.
- **Không sập khi mất kết nối**: khi back-end hoặc MySQL không chạy, front-end vẫn hiển thị trang với thông báo lỗi rõ ràng (HTTP 502/503) thay vì sập.
- **Điện thoại**: giao diện dùng được trên màn hình điện thoại (CSS responsive).
- **Timeout**: front-end gọi back-end có timeout (mặc định 5 giây, biến `API_TIMEOUT`).
- **Tắt JavaScript**: trình duyệt tắt JavaScript vẫn dùng được đầy đủ chức năng (form gửi theo cách truyền thống, tải lại trang). Khi đó Sửa / Xóa dùng cột Thao tác trên từng dòng thay cho chọn dòng (mục 6). Riêng hộp thoại hỏi lưu dữ liệu đang nhập dở, hỏi khi sửa bản ghi khác (mục 6) và hộp xác nhận xóa cần JavaScript; khi tắt JavaScript, bấm Xóa là xóa ngay, và **Làm mới** đưa form về giá trị mặc định thay vì làm trống.
