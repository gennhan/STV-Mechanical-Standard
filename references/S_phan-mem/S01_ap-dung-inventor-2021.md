---
id: S01
title: Áp dụng bộ tiêu chuẩn vào Autodesk Inventor 2021 (mô hình 3D và bản vẽ 2D)
nhom: S – Áp dụng phần mềm
tieu_chuan: Ánh xạ các file A01–A05, B01, B03, C01–C04, C08, C10 sang thao tác Inventor 2021
nguon:
  - "Các file tiêu chuẩn của skill (cột 'File')"
  - "Đường dẫn menu: theo giao diện Inventor 2021 tiếng Anh. Vị trí có thể khác ở bản Việt hóa hoặc template cơ quan – xác minh bằng ảnh chụp màn hình qua MCP trước khi hướng dẫn người dùng"
phien_ban: 2026-12 (Đợt 1; xác minh một phần trên máy 01/12/2026)
trang_thai: "draft ⚠️ đã xác minh style/layer/template HSTK (mục 0); đường dẫn menu và ánh xạ khung tên chưa kiểm hết"
tu_khoa: [Inventor 2021, Styles Editor, Standard, First Angle, Limits/Fits, Feature Control Frame, Surface Texture, Section View, Title Block, iProperties, iLogic, HSTK]
---

# S01 – Áp dụng tiêu chuẩn trong Inventor 2021

> Skill Inventor dùng file này **cùng** skill `tieu-chuan-co-khi`. Tra **nội dung tiêu chuẩn** ở file A/B/C. File này chỉ nói **làm thế nào trong Inventor**. Môi trường của người dùng: Inventor 2021, MCP Inventor tự build, iLogic xuất HSTK, template khung tên HSTK có sẵn.

## 0. Đã xác minh trên máy người dùng (01/12/2026 – `_sources/bien-ban-test-inventor-2026-12-01.md`)
Đường dẫn template cụ thể của máy đặt trong `config/site.local.json` (xem INTEGRATION.md), không ghi cứng trong skill.

| Mục | Trị số thực tế của template HSTK cơ quan | So với skill |
|---|---|---|
| Drafting standard | "TCVN", **First Angle = True** | Đúng C03 §1 |
| Dimension style | "TCVN", mm, 1 chữ số thập phân, mũi tên tô đặc | Đúng C04 |
| Text style | "TCVN 2.5" – Arial, **cao 2,5 mm** | C02 ghi 3,5 mm → **theo template cơ quan** (quy tắc 1 SKILL.md) |
| Layer | Nét đậm 0,5; Nét mảnh 0,25; Nét khuất 0,25 (nét đứt); Đường tâm 0,25 (gạch chấm dài); Kích thước 0,25; Mặt cắt 0,2 | Phù hợp C02 §2 |
| Tờ có sẵn | Danh kê, Bảng kê, Bản vẽ lắp, Sơ đồ nguyên lý, BVCT; sheet format A4 D KTM … A0 N KTM, A0–A3 N BL, A4 D BK | C01, C09 |
| Ô vật liệu khung tên | Lấy **tên vật liệu Inventor** (ra "Steel, Carbon") ⚠️ | Phải có thư viện vật liệu tên TCVN (C08 §8, F01 §7) trước khi xuất HSTK |
| Ô khối lượng | Hiện "0.7 kg" – **dấu chấm**, 1 chữ số ⚠️ | A01: dấu phẩy → sửa định dạng thuộc tính trong title block |
| Ô tên chi tiết | Không lấy *Description* (nghi *Title*) ⚠️ | Cần bảng ánh xạ ô ↔ iProperty |
| Ô ký tên | Có sẵn họ tên, ngày mẫu ⚠️ | iLogic xuất HSTK phải ghi đè |

## 1. Thiết lập template / Style (làm một lần, kiểm tra mỗi bản vẽ)
| Nội dung | Thao tác Inventor 2021 | Giá trị yêu cầu | File chuẩn |
|---|---|---|---|
| Chuẩn bản vẽ | *Manage → Styles Editor → Standard* | Theo template HSTK (gốc ISO) | C01–C04 |
| **Phương pháp chiếu** | *Standard → View Preferences → Projection Type* | **First Angle** | C03 §1 |
| Dấu thập phân | *Standard → General → Decimal Marker* | **Comma (,)** | A01 §6.1 |
| Nét vẽ | *Standard → Object Defaults* + *Layers* (Visible, Hidden, Center, Hatch, Dimension, Symbol…) | Đậm 0,5 (hoặc 0,7). Mảnh 0,25 (0,35). Hidden = nét đứt mảnh. Center = gạch chấm mảnh | C02 §2 |
| Chữ | *Text Styles* | Theo template cơ quan (đã xác minh: TCVN 2.5, Arial). Không có template: chữ số kích thước 3,5 mm (A4–A2), font có dấu tiếng Việt | C02 §3 |
| Kích thước | *Dimension Styles → Units / Display / Text / Tolerance / Options* | Mũi tên kín 30°, chữ trên đường kích thước song song, bỏ số 0 thừa phía sau theo mẫu, không ghi đơn vị mm | C04 |
| Dung sai | *Dimension Style → Tolerance*: kiểu hiển thị Limits/Fits | Ký hiệu ISO (H7, g6). Sai lệch ghi chồng | A01 §6 |
| Nhám | *Surface Texture Styles* | Chuẩn ISO, cỡ chữ = h | B03 §4 |
| GD&T | *Feature Control Frame Styles*, *Datum Identifier Styles* | ISO: tam giác chuẩn tô đen | B01 §4–6 |
| Gạch mặt cắt | *Hatch* (trong Standard/Object Defaults) | ANSI31 / 45°, khoảng cách theo tỉ lệ | C03 §5 |
| Khổ giấy, khung, khung tên | *Drawing Resources → Sheet Formats / Borders / Title Blocks* | Khổ A, lề và khung tên theo mẫu HSTK | C01 |

## 2. Mô hình 3D (Part / Assembly)
- **Kích thước danh nghĩa** lấy theo dãy ưu tiên (A01 §7). Lỗ lắp ghép vẽ đúng danh nghĩa (Ø40, không vẽ Ø40,0125).
- **Dung sai trong mô hình**: *Parameters* hoặc *Edit Dimension → Tolerance* để gán sai lệch (Upper/Lower). Chọn *Nominal/Median/Upper/Lower* khi cần mô phỏng lắp ghép thực, ví dụ kiểm tra lắp chặt bằng *Analyze Interference*.
- **Lỗ**: lệnh *Hole* gán Clearance/Tapped/Drilled. Lỗ khoan có **đáy côn 118°/120°**; chiều sâu lỗ là phần trụ (C04 §7, C08 §6). Lỗ ren chọn ren hệ mét ISO.
- **Góc lượn, mép vát, rãnh thoát dao**: dựng đủ trên mô hình (C08 §6). Mép vát không chỉ dẫn có thể ghi chung trong yêu cầu kỹ thuật.
- **iProperties bắt buộc** (cấp dữ liệu cho khung tên): *Part Number* (ký hiệu bản vẽ = mã BOM), *Description* (tên chi tiết), *Material* (tên theo TCVN, ví dụ "Thép C45"), *Designer*, *Checked By*, *Mass* (tự tính). Thiếu thì **dừng**, báo người dùng (C10 A4, G2, G4).
- **Vật liệu**: tạo *Material Library* riêng của cơ quan với tên TCVN (C08 §5).

## 3. Bản vẽ 2D – trình tự thao tác
1. *New → template HSTK* (.idw). Kiểm tra §1: First Angle, dấu phẩy.
2. *Place Views → Base View*: hướng hình chiếu chính theo C03 §2 (trục nằm ngang). *Projected* để sinh hình chiếu bằng/cạnh. **Kiểm tra vị trí** theo góc chiếu thứ nhất (C10 B1).
3. Hình cắt: *Section* (đặt tên A, B…). *Section Participation = None* cho trục, bu lông, chốt, then trong bản vẽ lắp (C03 §4.5). Hình cắt riêng phần: *Break Out*. Cắt lìa: *Break*. Hình trích: *Detail* (nhãn `A (5:1)`). Hình chiếu phụ: *Auxiliary*.
4. Tắt *Tangent Edges* (Edit View → Display Options) hoặc đổi sang nét mảnh.
5. Đường tâm: *Annotate → Centerline / Center Mark / Centerline Bisector / Center Pattern*. Đường tâm kẻ quá đường bao 3–5 lần nét đậm (C02 §2.3).
6. Kích thước: *Annotate → Dimension* (thủ công) hoặc *Retrieve* (phải lọc). *Baseline*, *Ordinate*, *Chain* theo C04 §6. Lỗ: *Hole and Thread notes* (`<QTY>×Ø<HDIA>`).
7. Dung sai kích thước: chọn kích thước → *Edit → Precision and Tolerance*: *Limits/Fits – Show Tolerance* hoặc *Stacked*, nhập Hole/Shaft. **Đối chiếu `fit_lookup.py`** (C10 D2).
8. Nhám: *Annotate → Surface Texture* (√, √ gạch, √ vòng tròn). Nhám chung góc trên phải: *Sketched Symbol* trong template (`Ra (√)`) (B03 §5).
9. GD&T: *Feature Control Frame*, *Datum Identifier*. Gắn vào **cạnh/đường gióng** (bề mặt) hoặc **kích thước** (đường tâm) (B01 §5).
10. Yêu cầu kỹ thuật: *Text* phía trên khung tên, theo C08 §4 (dung sai chung, nhiệt luyện, góc lượn/vát không chỉ dẫn…).
11. Khung tên tự điền từ iProperties. Kiểm tra tỉ lệ, số tờ.
12. Chạy **checklist C10**. Xuất PDF (*Export → PDF*) với độ dày nét đúng (*Options → All colors as black*, *Vector resolution* ≥ 400 dpi).

## 4. Gợi ý tự động hóa (iLogic / MCP) – định hướng
- Quy tắc iLogic **kiểm tra trước khi xuất**: iProperties rỗng (Part Number, Material, Description) → cảnh báo. Có kích thước bị ghi đè giá trị (*Override*) → liệt kê.
- Dùng `fit_lookup.py` (ngoài Inventor) để sinh bảng sai lệch cho các kích thước có ghi miền dung sai, so với giá trị Inventor hiển thị.
- Khi MCP chụp ảnh bản vẽ, skill chạy checklist C10 bằng mắt (mục B1, C1–C2, E3, F1).
- Mã iLogic/MCP cụ thể thuộc **skill Inventor Automation** (xem INTEGRATION.md). Các lưu ý API phát hiện khi test: INTEGRATION.md §5.

## 5. Lỗi thường gặp trong Inventor
| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Hình chiếu bằng nằm trên hình chiếu đứng | Template ANSI (Third Angle) | Đổi Projection Type → First Angle, đặt lại view |
| Dấu thập phân là dấu chấm | Standard mặc định | Decimal Marker = Comma |
| Tam giác chuẩn rỗng, khung GD&T kiểu ANSI | Style ANSI | Đổi Datum/FCF style sang ISO |
| Trục bị gạch mặt cắt trong bản vẽ lắp | Section Participation mặc định | Đặt None cho trục, bu lông, chốt, then |
| Khối lượng/vật liệu khung tên sai | Material không gán, hoặc iProperties không cập nhật | Gán vật liệu, *Update Mass*, cập nhật bản vẽ |
| Kích thước Retrieve bị trùng/thừa | Lấy nguyên từ sketch | Xóa, ghi lại theo chuẩn kích thước (C04) |
