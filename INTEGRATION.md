# Tích hợp với skill Inventor Automation và SolidWorks Automation

Tài liệu cho người xây dựng skill thao tác phần mềm. Skill `tieu-chuan-co-khi` là **skill tri thức**: nó trả lời *giá trị nào, theo tiêu chuẩn nào*. Skill Automation trả lời *làm thế nào trong phần mềm*. Hai phía không chép nội dung của nhau.

## 1. Phân vai

| Việc | Skill tiêu chuẩn | Skill Automation |
|---|---|---|
| Chọn lắp ghép, dung sai, GD&T, nhám, cỡ chi tiết tiêu chuẩn | ✅ (A, B, D + script) | Gọi tra cứu, không tự đặt số |
| Quy ước bản vẽ, khung tên, yêu cầu kỹ thuật | ✅ (C01–C10) | Áp vào template/style |
| Tính bền sơ bộ | ✅ (E + `design_calc.py`) | Lấy kết quả ghi vào thuyết minh |
| Dựng mô hình, đặt hình chiếu, ghi kích thước, xuất PDF/HSTK | – | ✅ (MCP, iLogic, API SolidWorks) |
| Đường dẫn template, thư viện vật liệu, ánh xạ khung tên của máy | – (chỉ có mẫu `config/site.example.json`) | ✅ đọc `config/site.local.json` |

## 2. Cách liên kết (chọn một)

**Cách A – cài song song (khuyến nghị):** cài `tieu-chuan-co-khi` như một skill độc lập, rồi thêm vào SKILL.md của từng skill Automation đoạn sau:

```markdown
## Phụ thuộc: skill tieu-chuan-co-khi
- Mọi trị số dung sai, lắp ghép, nhám, GD&T, kích thước chi tiết tiêu chuẩn, quy ước bản vẽ và tính bền
  phải tra theo skill `tieu-chuan-co-khi` (đọc SKILL.md của nó trước). Không lấy trị số từ trí nhớ,
  không ghi cứng trị số vào mã iLogic/macro.
- Trị số số học lấy bằng script của skill đó với cờ `--json` (mục 4 INTEGRATION.md).
- Khi gặp nhãn ⚠️ hoặc mục "Chưa có" thì báo người dùng, không tự điền.
- Trước khi xuất bản vẽ: chạy checklist C10 của skill tiêu chuẩn.
- Template cơ quan được ưu tiên hơn đề xuất của skill tiêu chuẩn (quy tắc 1).
```

**Cách B – nhúng (git submodule):** đặt bộ này trong thư mục con của skill Automation, ví dụ `standards/`:
```
git submodule add <url-repo-tieu-chuan> standards
```
Khi đó đường dẫn trong đoạn trên đổi thành `standards/SKILL.md`, `standards/scripts/…`. Mỗi khi cập nhật tiêu chuẩn: `git submodule update --remote`.

Không chép rời từng file .md sang skill Automation: sẽ lệch phiên bản và mất phần kiểm chứng.

## 3. Ánh xạ bước tự động hóa → file tra

| Bước của skill Automation | Tra | Script (`--json`) |
|---|---|---|
| Dựng trục, bậc, vai, góc lượn, vát | E03, E10, D06, D07 §4, A06 | – |
| Rãnh then, lỗ ren, lỗ bu lông, lỗ khoét | D03, A07, D01, D02, C05 | `fit_lookup.py b N9` |
| Ghi dung sai kích thước (Limits/Fits) | A01–A04, A06, A07 | `fit_lookup.py D cls` |
| Ghi ren | A09, C05 | `thread_tol.py M10 6H/6g L` |
| Khung dung sai hình học | B01, B02, A06 §6 | `geom_tol.py kind D grade` |
| Ký hiệu nhám | B03 (ưu tiên bảng chuyên dùng A06…) | – |
| Bảng thông số bánh răng | A10, C07 | `gear_w.py m z` |
| Khung tên, vật liệu, khối lượng | C01, C08 §5, F01 | – |
| Yêu cầu kỹ thuật | C08 §4, A05 | – |
| Kiểm bản vẽ trước khi xuất | C10 | – |
| Thuyết minh tính toán | E01–E09 | `design_calc.py …` |

## 4. Giao diện dữ liệu cho mã tự động

Mọi script chạy bằng Python 3 thuần (không cần thư viện ngoài), đọc CSV trong `data/`. Thêm `--json` ở cuối lệnh → in **một dòng JSON**; lỗi → `{"error": "..."}` và mã thoát 2.

| Lệnh | JSON trả về (đơn vị) |
|---|---|
| `fit_lookup.py 25 k6 --json` | `{"D":25,"cls":"k6","type":"truc","upper_um":15,"lower_um":2,"IT_um":13}` (µm) |
| `fit_lookup.py 40 H7/s6 --json` | `{"hole":{…},"shaft":{…},"Smax_um","Smin_um","Nmax_um","Nmin_um","kind"}` |
| `fit_lookup.py 40 IT7 --json` | `{"D":40,"grade":"IT7","IT_um":25}` |
| `geom_tol.py daohuongkinh 30 7 --json` | `{"kind","D","grade","tol_um":25}` (µm) |
| `thread_tol.py M10 6H/6g 15 --json` | `{"classes":[{"cls":"6H","D2":[min,max,ES,EI],"D1":[…]},{"cls":"6g","d2":[…],"dmaj":[…]}],"engagement":{"group","S_max","N_max"}}` (mm; ES/EI µm) |
| `gear_w.py 3 50` | văn bản: `zn`, `W` (mm) – gọi hàm `W(m, z, x, zn, alpha, beta)` khi cần số |
| `design_calc.py <lệnh> … --json` | dict kết quả (N, mm, MPa, N·mm) |

Gọi từ **iLogic (VB.NET)**:
```vbnet
Dim psi As New System.Diagnostics.ProcessStartInfo("python", """<skill>\scripts\fit_lookup.py"" 25 k6 --json")
psi.UseShellExecute = False : psi.RedirectStandardOutput = True : psi.CreateNoWindow = True
Dim p = System.Diagnostics.Process.Start(psi) : Dim js As String = p.StandardOutput.ReadToEnd() : p.WaitForExit()
' Đọc upper_um/lower_um từ js rồi gán: dim.Tolerance.SetToFits(...) hoặc SetToDeviation(upper/10000, lower/10000)  (đơn vị nội bộ cm)
```
Gọi từ **Python (MCP server tự build)**: `sys.path.insert(0, "<skill>/scripts"); from fit_lookup import deviation, fit`.

Hiển thị trên bản vẽ dùng **dấu phẩy thập phân** (A01 §6.1); JSON dùng dấu chấm (máy đọc).

## 5. Lưu ý API Inventor 2021 rút ra từ test (01/12/2026)
Chi tiết: `_sources/bien-ban-test-inventor-2026-12-01.md`.
1. `sketch_draw` của MCP: line và arc vẽ rời **không tạo profile kín**. Rãnh then/biên dạng có cung nên tạo bằng iLogic với `SketchPoints` dùng chung (`SketchLines.AddByTwoPoints(p1, p2)`, `SketchArcs.AddByCenterStartEndPoint`).
2. Phác thảo trên mặt **XZ: trục X của sketch ngược trục X mô hình**. Luôn kiểm bằng `sketch.SketchToModelSpace` trước khi đặt hình theo tọa độ mô hình.
3. Mã iLogic có Sub/Function phụ phải viết dạng `Sub Main() … End Sub`. Đã có một lần gọi treo 140 s – nên đặt timeout và kiểm `inventor_status` sau khi lỗi.
4. `Sheet.Centerlines.Add` với điểm trên tờ lỗi E_FAIL → vẽ đường tâm bằng `DrawingSketch` trên layer "Duong tam" (hoặc bổ sung công cụ centerline cho MCP dựa trên cạnh mô hình).
5. Hình cắt tạo bằng `AddSectionView` bị **khóa thẳng hàng** với hình gốc; `SectionDrawingView` không có `BreakAlignment` → cần công cụ MCP riêng cho mặt cắt rời (tìm thuộc tính/cách bỏ căn chỉnh trong API 2021 rồi đặt lại `Center`).
6. Template HSTK: ô vật liệu lấy tên vật liệu Inventor; ô khối lượng hiện dấu chấm; ô tên chi tiết không lấy *Description*; ô ký có tên mẫu → sửa template hoặc để iLogic ghi đè (S01 §0).

SolidWorks 2024: chưa test trên máy (S02 còn draft).

## 6. Quy tắc phối hợp
- Thứ tự ưu tiên khi mâu thuẫn: **mẫu HSTK/quy định cơ quan → yêu cầu chức năng → skill tiêu chuẩn → mặc định phần mềm** (Content Center, Toolbox, Design Accelerator).
- Skill Automation **phải hiển thị cho người dùng** mọi cờ ⚠️ và [KN] của trị số đã dùng.
- Không ghi cứng trị số tiêu chuẩn trong mã iLogic/macro – luôn gọi script để khi bộ tiêu chuẩn sửa lỗi thì mã tự đúng.
- Sau khi cập nhật bộ tiêu chuẩn: chạy `python tests/run_tests.py` (phải ĐẠT) trước khi dùng.

## 7. Phiên bản
- `VERSION` theo dạng MAJOR.MINOR.PATCH. MAJOR đổi khi đổi tên file/cột CSV/khóa JSON (skill Automation phải sửa theo); MINOR khi thêm file/dữ liệu; PATCH khi sửa trị số, lỗi chữ.
- Nhật ký: `_sources/changelog.md`.
