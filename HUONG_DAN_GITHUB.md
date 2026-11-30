# Hướng dẫn đưa Dashboard Master Plan ĐGNK lên GitHub Pages

Áp dụng cho gói `pvep-masterplan-dgnk-v2.2.zip`. Thực hiện hoàn toàn trên trình duyệt (Chrome hoặc Edge), không cần cài Git. Thời gian khoảng 15 phút.

## 1. Chuẩn bị

1. Giải nén tệp zip. Thư mục `pvep-masterplan-dgnk` gồm:
   - `index.html`: dashboard (bắt buộc, phải nằm ở thư mục gốc của repository);
   - `.nojekyll`: tệp rỗng, báo GitHub không xử lý Jekyll;
   - `README.md`, `HUONG_DAN_GITHUB.md`: tài liệu;
   - thư mục `tools/`: công cụ dựng lại dashboard (không bắt buộc).
2. Mở thử `index.html` trên máy tính để chắc chắn dashboard chạy bình thường.
3. Trên macOS, tệp `.nojekyll` bị ẩn: nhấn `Cmd + Shift + .` trong Finder để hiện. Nếu thiếu tệp này, trang vẫn chạy vì dashboard chỉ có một tệp HTML.

## 2. Đăng nhập GitHub

Truy cập https://github.com, chọn **Sign in** (hoặc **Sign up** nếu chưa có tài khoản, dùng email công việc).

## 3. Tạo repository

1. Bấm dấu **+** góc trên bên phải → **New repository**.
2. **Repository name**: `pvep-masterplan-dgnk` (chữ thường, không dấu, không khoảng trắng).
3. Chọn **Public**. Với tài khoản miễn phí, GitHub Pages chỉ hoạt động với repository Public.
4. **Không** tích *Add a README file* (gói đã có README).
5. Bấm **Create repository**.

## 4. Tải tệp lên

1. Trên trang repository vừa tạo, bấm liên kết **uploading an existing file**.
2. Mở thư mục `pvep-masterplan-dgnk` trên máy, chọn **toàn bộ nội dung bên trong** (`index.html`, `.nojekyll`, `README.md`, `HUONG_DAN_GITHUB.md`, thư mục `tools`), kéo thả vào khung tải lên.
   - Kéo thả nội dung bên trong, **không** kéo cả thư mục ngoài; nếu kéo cả thư mục, `index.html` sẽ nằm trong thư mục con và trang báo lỗi 404.
   - Nút *choose your files* không chọn được thư mục; muốn tải thư mục `tools` phải kéo thả.
3. Chờ thanh tải lên chạy xong, cuộn xuống ô **Commit changes**, ghi `Dashboard v2.2`, bấm **Commit changes**.
4. Kiểm tra: trang repository hiện `index.html` ngay ở danh sách gốc (cùng cấp với `README.md`).

## 5. Bật GitHub Pages

1. Trong repository, chọn tab **Settings** → mục **Pages** (cột trái).
2. **Source**: chọn **Deploy from a branch**.
3. **Branch**: chọn `main`, thư mục `/ (root)` → bấm **Save**.
4. Chờ 1–5 phút. Theo dõi tại tab **Actions**: tác vụ *pages build and deployment* chuyển dấu tích xanh là hoàn tất.
5. Quay lại **Settings → Pages**, dòng *Your site is live at* hiện đường dẫn dạng:
   `https://<tên-tài-khoản>.github.io/pvep-masterplan-dgnk/`

## 6. Kiểm tra sau khi đưa lên

Mở đường dẫn trên điện thoại và máy tính, kiểm tra:

- [ ] Logo PVEP và tiêu đề hiển thị đúng, không lỗi font tiếng Việt;
- [ ] Nút **NTB1 / Khung chung** chuyển đổi được;
- [ ] Tab **Hành trình**: con tàu chạy, nút *Phát hành trình* hoạt động;
- [ ] Bấm một nhãn điều khoản (chấm xanh): cửa sổ nguyên văn mở ra, khoản được dẫn chiếu tô vàng;
- [ ] Tab **Văn bản & biểu mẫu**: nút *Tải mẫu chính thức (.doc)* (Mẫu 01 TT 79) và *Tải khung hồ sơ (.doc)* tải được tệp;
- [ ] Không có thanh cuộn ngang trên điện thoại.

Có thể gắn đường dẫn vào màn hình chính điện thoại: Safari → Chia sẻ → *Thêm vào MH chính*; Chrome Android → menu ⋮ → *Thêm vào màn hình chính*.

## 7. Cập nhật phiên bản mới (ví dụ từ v2.1 lên v2.2)

1. Vào repository → **Add file** → **Upload files**.
2. Kéo thả tệp `index.html` mới (và các tệp khác nếu có thay đổi). GitHub tự ghi đè tệp cùng tên.
3. Ghi nội dung commit, ví dụ `Cập nhật dữ liệu tuần 49/2026` → **Commit changes**.
4. Chờ 1–2 phút, mở lại trang và nhấn `Ctrl + F5` (máy tính) hoặc tải lại trang (điện thoại) để xóa bộ nhớ đệm.

Sửa dữ liệu không cần sửa giao diện: mở `index.html` bằng Notepad++ hoặc VS Code, tìm `const DATA = {`, sửa giá trị và giữ nguyên tên trường; hoặc sửa `tools/data_v2.json` rồi chạy `python tools/build.py`.

## 8. Xử lý sự cố

| Hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| Không thấy tab **Settings** | Tài khoản không phải chủ sở hữu repository | Đăng nhập đúng tài khoản tạo repository hoặc xin quyền Admin |
| Mục **Pages** báo cần nâng cấp | Repository đang để Private trên tài khoản miễn phí | Settings → General → Danger Zone → *Change visibility* → Public |
| Lỗi 404 | `index.html` nằm trong thư mục con; Pages chưa bật; chưa chờ đủ thời gian | Kiểm tra `index.html` ở thư mục gốc; kiểm tra Settings → Pages; chờ thêm 5 phút |
| Trang hiện nội dung README thay vì dashboard | Thiếu `index.html` ở thư mục gốc | Tải lại `index.html` vào thư mục gốc |
| Vẫn thấy phiên bản cũ | Bộ nhớ đệm trình duyệt hoặc Pages chưa triển khai xong | Xem tab Actions; nhấn `Ctrl + F5` |
| Tab Actions có dấu X đỏ | Lỗi triển khai tạm thời | Mở tác vụ lỗi → *Re-run jobs*, hoặc commit lại một thay đổi nhỏ |
| Liên kết văn bản gốc mở trang yêu cầu đăng nhập | Trang thuvienphapluat.vn giới hạn toàn văn | Đọc nguyên văn trong cửa sổ điều khoản của dashboard |

## 9. Lưu ý bảo mật

- Trang GitHub Pages công khai: ai có đường dẫn đều xem được. Thẻ `noindex` chỉ hạn chế công cụ tìm kiếm, không chặn truy cập.
- Dashboard hiện có thông tin nội bộ (VB 2895/TDKT-PTKD, tỷ lệ hợp tác PVEP–VSP–PTSC, tiến độ NTB1). Đề nghị xin ý kiến Lãnh đạo Ban và Ban CNTT&CĐS trước khi đưa lên repository Public; nếu cần hạn chế truy cập, cân nhắc lưu trên SharePoint nội bộ hoặc dùng phương án dữ liệu mã hóa.
- Chuyển repository sang Private trên tài khoản miễn phí sẽ làm trang Pages ngừng hoạt động.
