---
id: S02
title: Áp dụng bộ tiêu chuẩn vào SolidWorks 2024 (mô hình 3D và bản vẽ 2D)
nhom: S – Áp dụng phần mềm
tieu_chuan: Ánh xạ các file A01–A05, B01, B03, C01–C04, C08, C10 sang thao tác SolidWorks 2024
nguon:
  - "Các file tiêu chuẩn của skill (cột 'File')"
  - "Đường dẫn menu: theo giao diện SolidWorks 2024 tiếng Anh. Phải xác minh trên máy người dùng trước khi hướng dẫn chi tiết"
phien_ban: 2026-12 (Đợt 1)
trang_thai: draft (đường dẫn menu chưa kiểm tra trực tiếp trên máy người dùng)
tu_khoa: [SolidWorks 2024, Document Properties, Drafting Standard, ISO, First angle, Fit, Hole Wizard, Surface Finish, Geometric Tolerance, Datum Feature, Section View, Sheet Format, Custom Properties, DimXpert]
---

# S02 – Áp dụng tiêu chuẩn trong SolidWorks 2024

> Skill SolidWorks dùng file này **cùng** skill `tieu-chuan-co-khi`. Nội dung tiêu chuẩn ở file A/B/C. File này chỉ nói **làm thế nào trong SolidWorks**.

## 1. Thiết lập template (.drwdot / .prtdot) – làm một lần, kiểm tra mỗi bản vẽ
| Nội dung | Thao tác SolidWorks 2024 | Giá trị yêu cầu | File chuẩn |
|---|---|---|---|
| Chuẩn bản vẽ | *Tools → Options → Document Properties → Drafting Standard* | **ISO** (lưu thành chuẩn riêng của cơ quan, ví dụ "TCVN-HSTK") | C01–C04 |
| **Phương pháp chiếu** | *Sheet Properties → Type of projection* | **First angle** | C03 §1 |
| Đơn vị, dấu thập phân | *Document Properties → Units*: MMGS. Dấu thập phân: chọn dấu phẩy trong mục dimension/units (vị trí mục tùy phiên bản – xác minh trên máy) | mm, **dấu phẩy** | A01 §6.1 |
| Nét vẽ | *Document Properties → Line Font* (Visible, Hidden, Sketch, Crosshatch, Center…), *Line Thickness* | Thick 0,5 (0,7). Thin 0,25 (0,35) | C02 §2 |
| Chữ | *Annotations → Font* | 3,5 mm, font có dấu tiếng Việt | C02 §3 |
| Kích thước | *Document Properties → Dimensions* | Mũi tên kín, chữ *above line / aligned*, bỏ số 0 thừa theo mẫu | C04 |
| Nhám | *Annotations → Surface Finishes* | ISO, chọn kiểu ghi ISO 1302 thống nhất với mẫu HSTK | B03 §4 |
| GD&T, chuẩn | *Annotations → Geometric Tolerances*, *Datums* | ISO: tam giác tô đen | B01 |
| Gạch mặt cắt | *Document Properties → Area Hatch/Fill* | ANSI31 / ISO (Steel) 45° | C03 §5 |
| Khổ, khung, khung tên | *Sheet Format* (.slddrt), liên kết `$PRPSHEET:"…"` | Theo mẫu HSTK | C01 |

## 2. Mô hình 3D
- Kích thước danh nghĩa theo dãy ưu tiên (A01 §7). Vẽ đúng danh nghĩa.
- **Hole Wizard**: chọn chuẩn **ISO**, loại Hole/Tap/Counterbore/Countersink. Mục *Tolerance/Precision* gán miền dung sai lỗ (H7…). Lỗ khoan có đáy côn. Chiều sâu là phần trụ.
- Góc lượn, mép vát, rãnh thoát dao dựng đủ (C08 §6).
- **Custom Properties bắt buộc**: `PartNo` (= mã BOM), `Description`, `Material` (`"SW-Material@part"` liên kết vật liệu thực), `DrawnBy`, `CheckedBy`, `Weight` (`"SW-Mass@part"`). Thiếu thì dừng, báo người dùng.
- **Vật liệu**: *Custom Material Library* với tên theo TCVN (C08 §5).
- **MBD/DimXpert** (nếu dùng): khai báo *General tolerance* theo ISO 2768 trùng với câu dung sai chung của bản vẽ (A05 §6).

## 3. Bản vẽ 2D – trình tự thao tác
1. *New Drawing → template HSTK*. Kiểm tra First angle, ISO, dấu phẩy.
2. *View Palette / Model View*: chọn hình chiếu chính (C03 §2). *Projected View* cho hình chiếu khác. Kiểm tra vị trí theo góc chiếu thứ nhất (C10 B1).
3. Hình cắt: *Section View* (A–A). Bản vẽ lắp: *Section Scope / Excluded components* cho trục, bu lông, chốt, then. Gân: *Exclude ribs from section*. Hình cắt riêng phần: *Broken-out Section*. Cắt lìa: *Break* (một kiểu nét cho cả bản vẽ). Hình trích: *Detail View* (`A (5:1)`). Hình chiếu phụ: *Auxiliary View*.
4. Ẩn *Tangent Edges* (*Display → Tangent Edges Removed*) hoặc đổi sang kiểu nét mảnh.
5. Đường tâm: *Centerline*, *Center Mark* (tự động tùy chọn *Auto insert on view creation*).
6. Kích thước: *Smart Dimension*, *Baseline*, *Ordinate*, *Chain*. *Model Items* chỉ dùng khi lọc lại (C04 §1, §6). Lỗ: *Hole Callout*.
7. Dung sai: *Dimension PropertyManager → Tolerance/Precision*: *Fit / Fit with tolerance / Fit (tolerance only)*, chọn *Classification*, Hole fit, Shaft fit. Hoặc *Bilateral / Symmetric / Limit* với trị số. **Đối chiếu `fit_lookup.py`**.
8. Nhám: *Annotation → Surface Finish*. Nhám chung góc trên phải: *Block* trong sheet format hoặc Note.
9. GD&T: *Geometric Tolerance*, *Datum Feature*. Gắn vào **cạnh** (bề mặt) hoặc **kích thước** (đường tâm) (B01 §5).
10. Yêu cầu kỹ thuật: *Note* phía trên khung tên (C08 §4).
11. Khung tên tự cập nhật từ Custom Properties. Kiểm tra tỉ lệ sheet, số tờ.
12. Chạy **checklist C10**. Xuất PDF (*Save As → PDF*, tùy chọn *Print in black & white*, *High quality*).

## 4. Lỗi thường gặp trong SolidWorks
| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Hình chiếu bố trí kiểu Mỹ | Template ANSI / Third angle | Sheet Properties → First angle |
| Tam giác chuẩn rỗng | Chuẩn ANSI | Drafting Standard ISO |
| Trục bị gạch trong hình cắt lắp | Không loại trừ | Excluded components |
| Kích thước Model Items lặp | Chèn tự động | Xóa, ghi lại theo C04 |
| Khung tên không cập nhật vật liệu/khối lượng | Custom Property gõ tay | Liên kết `SW-Material`, `SW-Mass` |
