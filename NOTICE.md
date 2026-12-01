# Nguồn tài liệu, bản quyền và giới hạn sử dụng

## 1. Tính chất của bộ dữ liệu
- Đây là **tài liệu tra cứu kỹ thuật nội bộ** do người dùng tổng hợp để phục vụ thiết kế. Đây **không phải** văn bản tiêu chuẩn chính thức.
- Các trị số được chép lại hoặc tính lại từ tài liệu nguồn liệt kê ở mục 2, có kiểm chứng (xem `_sources/bien-ban-kiem-chung.md`). Khi dùng cho hồ sơ chính thức, đối chiếu với **bản tiêu chuẩn TCVN/ISO hiện hành** do cơ quan có thẩm quyền phát hành.
- Hiệu lực của các TCVN trích dẫn **chưa được đối chiếu với danh mục tiêu chuẩn hiện hành**.
- Phần tính bền (nhóm E) là phương pháp sơ bộ theo giáo trình; không thay thế quy phạm chuyên ngành.

## 2. Tài liệu nguồn và chủ sở hữu bản quyền
| Tài liệu | Chủ sở hữu / nhà xuất bản | Dùng cho |
|---|---|---|
| Ninh Đức Tốn – *Sổ tay dung sai lắp ghép* (2005) | Tác giả và nhà xuất bản (xem bản gốc) | A02–A10, B02, B03 |
| Trần Hữu Quế – *Vẽ kỹ thuật cơ khí* T1, T2; Trần Hữu Quế, Nguyễn Văn Tuấn – *Vẽ kỹ thuật theo tiêu chuẩn quốc tế* | Tác giả và nhà xuất bản (xem bản gốc) | C01–C10, D01–D04 |
| R.G. Budynas, J.K. Nisbett – *Shigley's Mechanical Engineering Design*, 10th ed. | McGraw-Hill Education | E01–E09, F01, đối chứng A, D |
| P.I. Orlov – *Cẩm nang cơ khí (Nguyên lý thiết kế)* T1 (bản dịch tiếng Việt) | Tác giả, người dịch / NXB Hải Phòng | E10 |
| MISUMI Technical Data | MISUMI Corporation | D02, D05, D06, E04, F01 |
| Catalog ổ lăn NSK, SKF | NSK Ltd., SKF Group | D06, A06 |
| Nguyễn Đắc Lộc – *Sổ tay công nghệ chế tạo máy* T1 | Tác giả và nhà xuất bản (xem bản gốc) | đối chứng |
| Tiêu chuẩn TCVN, ISO, JIS được trích qua các tài liệu trên | Cơ quan tiêu chuẩn tương ứng | toàn bộ |

## 3. Giới hạn chia sẻ
- Nhiều bảng số là **bản chép lại từ tài liệu có bản quyền**. Dùng nội bộ để tra cứu thiết kế là mục đích dự kiến.
- **Không công bố công khai** (repository public, website, bán lại) khi chưa được phép của chủ sở hữu bản quyền hoặc chưa có ý kiến pháp lý. Khuyến nghị lưu ở **repository riêng tư (private)**.
- Không đưa kèm bản PDF/ảnh chụp/bản trích văn bản của tài liệu nguồn (thư mục `_khao-sat`) vào kho mã – đã chặn bằng `.gitignore`.
- Mã nguồn script (`scripts/`, `tests/`, `_sources/verify_all.py`) do người dùng sở hữu; giấy phép chưa chọn (mặc định: giữ toàn quyền).

## 4. Nhãn trong tài liệu
- **[KN]**: kinh nghiệm thông dụng, không trích từ tài liệu nguồn.
- **⚠️**: trị số nghi vấn hoặc chưa đủ nguồn – phải đối chiếu trước khi dùng.
