# Dashboard Master Plan Điện gió ngoài khơi – PVEP (v2.2)

Dashboard trực quan quy trình phát triển dự án điện gió ngoài khơi (ĐGNK) của PVEP theo kế hoạch triển khai 10 bước của Petrovietnam.
Đơn vị lập: Ban Phát triển và Kinh doanh Sản phẩm mới – PVEP.

## Cấu trúc thư mục

```
pvep-masterplan-dgnk/
├── index.html            Dashboard (một tệp tự chứa: giao diện, dữ liệu, logo, font)
├── .nojekyll
├── README.md
├── HUONG_DAN_GITHUB.md   Các bước đưa lên GitHub Pages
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

## Nội dung (10 phân hệ)

| Phân hệ | Nội dung |
|---|---|
| Tổng quan | Bản đồ hành trình thu nhỏ (vị trí con tàu), mốc kế tiếp, mốc ràng buộc cứng, tình trạng bước 01, mô hình hợp tác đề xuất (NTB1) |
| Hành trình dự án | Bản đồ biển động: con tàu đi qua 10 trạm, cổng GATE trên từng trạm, trang trại gió và đường truyền tải xuất hiện ở bước 08–09; nút phát hành trình; bấm trạm để xem chi tiết bước |
| Quy trình 10 bước | Theo slide Petrovietnam: Project setup → Repowering and maintenance; hình ảnh động, trình chiếu từng bước; việc chính, kết quả, cổng quyết định, căn cứ, biểu mẫu |
| Thủ tục đầu tư | Một luồng duy nhất (khảo sát trước → giao nộp kết quả → chấp thuận CTĐT tại UBND tỉnh) với liên kết điều khoản |
| Tiến độ | Gantt 10 bước 2026–2036, mốc chính, vạch “Hôm nay” |
| Cổng quyết định | GATE 0–8: PASS/HOLD/REJECT, cấp quyết định |
| Rủi ro | Ma trận 5×5, top 8 rủi ro đường găng NTB1 |
| Văn bản & biểu mẫu | Tìm từ khóa trong 20 điều khoản trích nguyên văn; văn bản pháp luật có liên kết; biểu mẫu kèm khung hồ sơ và nút tải (.doc) |
| Tham khảo quốc tế | Anh, Hà Lan, Đan Mạch, Nhật Bản, Australia, Hàn Quốc, Ngân hàng Thế giới |
| Việc cần làm | Việc tiếp theo của NTB1 và nội dung cần xác minh |

Nút **NTB1 / Khung chung**:
- **NTB1**: đã có QĐ 138/QĐ-BNNMT ngày 14/01/2026; PVEP đã đề xuất Petrovietnam giao nhiệm vụ (VB 2895, 13/11/2026); COD 03/2035.
- **Khung chung**: khu vực mới, bắt đầu từ đầu (T0 = 01/2027), gồm thủ tục xin giao khảo sát và giao khu vực biển; COD 07/2035.

## Dẫn chiếu điều khoản

- Mọi nhãn điều khoản là nút bấm. **Chấm xanh**: mở cửa sổ đọc nguyên văn điều đó ngay trong dashboard, khoản/điểm được dẫn chiếu tô vàng; có nút mở văn bản gốc và sao chép trích dẫn.
- Nguyên văn 39 điều trích từ bộ tài liệu dự án: Luật Điện lực 61/2024 (Điều 26–29, 31, 44), NĐ 58/2025 (Điều 25–30, bản gốc chưa cập nhật NĐ 243/2026), NQ 253/2025 (Điều 10–12, 16), Luật Đầu tư 143/2025 (Điều 24, 25, 29, 33), TT 79/2025 (Điều 3–6), NĐ 272/2026 (Điều 5–8, 10, 13; bản quét đã nhận dạng chữ), Luật BVMT 72/2020 (Điều 30–32, 34, 39, 43; văn bản gốc), Luật Xây dựng 135/2025 (Điều 23, 24, 43).
- **Chấm xám**: bộ tài liệu chưa có bản chữ (hiện còn NĐ 11/2021 và các văn bản chỉ có liên kết tra cứu); cửa sổ ghi rõ tình trạng và mở liên kết văn bản.
- Liên kết thuvienphapluat.vn có kèm `#dieu_N`; nếu trang không tự cuộn tới điều, dùng nội dung trích trong dashboard. Một số trang yêu cầu tài khoản.

## Biểu mẫu

- **Có mẫu quy định**: Mẫu số 01 TT 79/2025 (đơn đề nghị khảo sát kèm bảng tọa độ VN-2000) có nút **Tải mẫu chính thức (.doc)**; Mẫu 01, 05 NĐ 11/2021 chưa có trong bộ tài liệu, nút mở văn bản gốc để tải phụ lục.
- **Có thành phần hồ sơ theo quy định**: khung hồ sơ liệt kê thành phần rút từ văn bản pháp luật, mỗi mục gắn điều khoản; số hiệu mẫu ghi <CẦN_XÁC_MINH>.
- **Không có mẫu quy định**: khung gợi ý do Ban lập, ghi rõ không phải biểu mẫu nhà nước.
- Nút **Tải khung (.doc)** tạo tệp Word gồm bảng TT – Nội dung – Căn cứ – Đầu mối – Tình trạng để giao việc.

## Cập nhật dữ liệu

- Sửa nhanh: mở `index.html`, tìm `const DATA = {`, sửa giá trị, giữ nguyên tên trường.
- Hoặc sửa `tools/data_v2.json`, rồi chạy `python tools/build.py` (Python 3, không cần thư viện ngoài).

Trường chính: `baselines.ntb1.buocHienTai` và `tienDoBuoc` (bước đang thực hiện, tỷ lệ 0–1), `trangThai` (danh sách `done:` / `doing:` / `todo:`), `moc` (mốc), `rangBuoc` (hạn cứng), `thuTuc[].ntb1` (`done` / `doing` / `todo`).

## Ràng buộc kỹ thuật

- Một tệp HTML; không máy chủ, không cơ sở dữ liệu; không dùng localStorage, sessionStorage, cookie.
- Không tải thư viện, font hay hình ảnh từ bên ngoài; logo và font được nhúng sẵn.
- Mobile-first, không cuộn ngang; tôn trọng thiết lập giảm chuyển động.

## Lịch sử phiên bản

- **v2.2 (30/11/2026):** Bổ sung nguyên văn TT 79/2025, NĐ 272/2026, Luật BVMT, Luật Xây dựng 2025 (tổng 39 điều); Mẫu số 01 TT 79 tải được dạng Word; sửa căn cứ thành phần hồ sơ khảo sát từ “TT 79 Điều 2” thành Điều 3; khung hồ sơ CTĐT theo NĐ 272 Điều 7 khoản 3, Điều 8, Điều 10; khung hồ sơ ĐTM theo Luật BVMT Điều 31, 32, 34; Pre-FS/FS theo Luật Xây dựng Điều 23 khoản 5, Điều 24; miễn giấy phép xây dựng công trình trên biển (Luật Xây dựng Điều 43 khoản 2 điểm d); thời hạn thủ tục giao khảo sát theo TT 79 Điều 4.
- **v2.1 (27/11/2026):** Thêm phân hệ Hành trình dự án (bản đồ 10 trạm, con tàu theo vị trí thực tế NTB1/Khung chung) và bản thu nhỏ trên Tổng quan; điều khoản mở nguyên văn trong dashboard, tô khoản/điểm được dẫn chiếu; tìm kiếm trong điều khoản; khung hồ sơ và nút tải .doc cho 12 biểu mẫu; bổ sung căn cứ (NĐ 58 Điều 25 k1 điểm a cho mốc CTĐT trước 01/01/2031; Luật Đầu tư Điều 24 k10, 25 k3; Luật Điện lực Điều 31, 44); thanh điều hướng dưới: Tổng quan · Hành trình · Thủ tục · Tiến độ · Thêm.
- **v2.0 (27/11/2026):** Quy trình 10 bước theo slide Petrovietnam; phân biệt NTB1 (đã có QĐ 138) và Khung chung (từ đầu dự án); logo và bộ màu theo brand kit PVEP; bỏ dải cảnh báo đầu trang; thay Ban Pháp chế bằng Ban Chiến lược và Quản trị rủi ro; bỏ Kịch bản A, chỉ giữ một luồng thủ tục; liên kết điều khoản và danh mục biểu mẫu; rút gọn nội dung.
- **v1.0 (26/11/2026):** Phiên bản đầu.
