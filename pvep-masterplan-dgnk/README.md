# Dashboard Master Plan Điện gió ngoài khơi – PVEP (v2.0)

Dashboard trực quan quy trình phát triển dự án điện gió ngoài khơi (ĐGNK) của PVEP theo kế hoạch triển khai 10 bước của Petrovietnam.
Đơn vị lập: Ban Phát triển và Kinh doanh Sản phẩm mới – PVEP.

## Cấu trúc thư mục

```
pvep-masterplan-dgnk/
├── index.html            Dashboard (một tệp tự chứa: giao diện, dữ liệu, logo, font)
├── .nojekyll
├── README.md
└── tools/                Dựng lại index.html (không bắt buộc)
    ├── data_v2.json      Dữ liệu (nguồn để cập nhật)
    ├── template.html     Giao diện
    ├── build.py          Ghép dữ liệu + giao diện → ../index.html
    └── assets/           Logo PVEP, font Inter và Sora (SIL OFL 1.1)
```

## Đưa lên GitHub Pages

1. Tạo repository, tải toàn bộ thư mục lên nhánh `main` (gồm tệp `.nojekyll`).
2. Settings → Pages → Deploy from a branch → `main` / `(root)` → Save.
3. Sau 1–2 phút, Dashboard có tại `https://<tài-khoản>.github.io/<tên-repo>/`.

Dashboard không có đăng nhập. Đường link GitHub Pages công khai với người có link; không đưa thông tin mật lên repository công khai.

## Nội dung (9 phân hệ)

| Phân hệ | Nội dung |
|---|---|
| Tổng quan | Vị trí trên quy trình 10 bước, mốc kế tiếp, mốc ràng buộc cứng, tình trạng bước 01, mô hình hợp tác đề xuất (NTB1) |
| Quy trình 10 bước | Theo slide Petrovietnam: Project setup → Repowering and maintenance; hình ảnh động, trình chiếu từng bước; việc chính, kết quả, cổng quyết định, căn cứ, biểu mẫu |
| Thủ tục đầu tư | Một luồng duy nhất (khảo sát trước → giao nộp kết quả → chấp thuận CTĐT tại UBND tỉnh) với liên kết điều khoản |
| Tiến độ | Gantt 10 bước 2026–2036, mốc chính, vạch “Hôm nay” |
| Cổng quyết định | GATE 0–8: PASS/HOLD/REJECT, cấp quyết định |
| Rủi ro | Ma trận 5×5, top 8 rủi ro đường găng NTB1 |
| Văn bản & biểu mẫu | Văn bản pháp luật có liên kết, biểu mẫu phân loại theo tình trạng |
| Tham khảo quốc tế | Anh, Hà Lan, Đan Mạch, Nhật Bản, Australia, Hàn Quốc, Ngân hàng Thế giới |
| Việc cần làm | Việc tiếp theo của NTB1 và nội dung cần xác minh |

Nút **NTB1 / Khung chung**:
- **NTB1**: đã có QĐ 138/QĐ-BNNMT ngày 14/01/2026; PVEP đã đề xuất Petrovietnam giao nhiệm vụ (VB 2895, 13/11/2026); COD 03/2035.
- **Khung chung**: khu vực mới, bắt đầu từ đầu (T0 = 01/2027), gồm thủ tục xin giao khảo sát và giao khu vực biển; COD 07/2035.

## Liên kết điều khoản

- Văn bản trên thuvienphapluat.vn: liên kết dạng `...aspx#dieu_27` mở thẳng tới Điều 27.
- Văn bản ghi “Liên kết tra cứu”: mở trang tìm kiếm văn bản; cần cập nhật đường dẫn trực tiếp khi có.
- Một số trang văn bản yêu cầu tài khoản để xem toàn văn.

## Cập nhật dữ liệu

- Sửa nhanh: mở `index.html`, tìm `const DATA = {`, sửa giá trị, giữ nguyên tên trường.
- Hoặc sửa `tools/data_v2.json`, rồi chạy `python tools/build.py` (Python 3, không cần thư viện ngoài).

Trường chính: `baselines.ntb1.buocHienTai` và `tienDoBuoc` (bước đang thực hiện, tỷ lệ 0–1), `trangThai` (danh sách `done:` / `doing:` / `todo:`), `moc` (mốc), `rangBuoc` (hạn cứng), `thuTuc[].ntb1` (`done` / `doing` / `todo`).

## Ràng buộc kỹ thuật

- Một tệp HTML; không máy chủ, không cơ sở dữ liệu; không dùng localStorage, sessionStorage, cookie.
- Không tải thư viện, font hay hình ảnh từ bên ngoài; logo và font được nhúng sẵn.
- Mobile-first, không cuộn ngang; tôn trọng thiết lập giảm chuyển động.

## Lịch sử phiên bản

- **v2.0 (27/11/2026):** Quy trình 10 bước theo slide Petrovietnam; phân biệt NTB1 (đã có QĐ 138) và Khung chung (từ đầu dự án); logo và bộ màu theo brand kit PVEP; bỏ dải cảnh báo đầu trang; thay Ban Pháp chế bằng Ban Chiến lược và Quản trị rủi ro; bỏ Kịch bản A, chỉ giữ một luồng thủ tục; liên kết điều khoản và danh mục biểu mẫu; rút gọn nội dung.
- **v1.0 (26/11/2026):** Phiên bản đầu.
