# Tích hợp với skill Inventor Automation và SolidWorks Automation (Claude + Antigravity)

Tài liệu này dành cho người xây dựng skill thao tác phần mềm. STV Mechanical Standard (`tieu-chuan-co-khi`) là **skill tri thức**: nó trả lời *giá trị nào, theo tiêu chuẩn nào*. Skill Automation trả lời *làm thế nào trong phần mềm*. Hai phía không chép nội dung của nhau.

Bộ này viết theo định dạng Agent Skills (thư mục + `SKILL.md` có frontmatter `name`, `description`). **Claude** (ứng dụng, Claude Code) và **Google Antigravity** (App, IDE, CLI) đều đọc định dạng này, nên cùng một thư mục dùng được cho cả hai nền tảng mà không phải chuyển đổi.

## 1. Phân vai

| Việc | Skill tiêu chuẩn | Skill Automation |
|---|---|---|
| Chọn lắp ghép, dung sai, GD&T, nhám, cỡ chi tiết tiêu chuẩn | ✅ (A, B, D + script) | Gọi tra cứu, không tự đặt số |
| Quy ước bản vẽ, khung tên, yêu cầu kỹ thuật | ✅ (C01–C10) | Áp vào template/style |
| Tính bền sơ bộ | ✅ (E + `design_calc.py`) | Lấy kết quả ghi vào thuyết minh |
| Dựng mô hình, đặt hình chiếu, ghi kích thước, xuất PDF/HSTK | – | ✅ (MCP, iLogic, API SolidWorks) |
| Đường dẫn template, thư viện vật liệu, ánh xạ khung tên của máy | – (chỉ có mẫu `config/site.example.json`) | ✅ đọc `config/site.local.json` |

## 2. Cách liên kết

### Cách A – nhúng bằng git submodule (khuyến nghị)
Đặt bộ tiêu chuẩn trong thư mục con `standards/` của skill Automation:

```
inventor-automation-skill/        ← repo skill Automation
├── SKILL.md
├── references/  scripts/  ...
└── standards/                    ← submodule STV-Mechanical-Standard, khóa ở một tag
    ├── SKILL.md  INTEGRATION.md  references/  data/  scripts/
    └── config/site.local.json    (riêng máy, không lên Git)
```

Vì sao khuyến nghị:
- Skill tự đủ: cài một thư mục là có cả tiêu chuẩn, trên Claude hay Antigravity đều như nhau.
- Đường dẫn `standards/...` tính từ thư mục skill luôn đúng, không phụ thuộc máy.
- Mỗi phiên bản skill Automation gắn với **một tag** tiêu chuẩn (ví dụ `v1.1.0`); sửa tiêu chuẩn không làm hỏng ngang skill đang chạy.

Lệnh (Git Bash, đứng trong thư mục gốc repo skill Automation):
```bash
git submodule add https://github.com/gennhan/STV-Mechanical-Standard.git standards
cd standards && git checkout v1.1.0 && cd ..
git add .gitmodules standards
git commit -m "Nhúng STV Mechanical Standard v1.1.0"
git push
```

Nâng phiên bản tiêu chuẩn về sau:
```bash
cd standards && git fetch --tags && git checkout v1.2.0 && cd ..
python standards/tests/run_tests.py          # phải ĐẠT
git add standards && git commit -m "Nâng STV Mechanical Standard lên v1.2.0" && git push
```
Không dùng `git submodule update --remote` cho bản đang dùng thật: lệnh này kéo commit mới nhất của nhánh, bỏ qua việc khóa tag.

Lưu ý khi dùng submodule:
- Clone ở máy khác: `git clone --recurse-submodules <url-skill-automation>`. Đã clone thiếu thì chạy `git submodule update --init`. Nếu không, `standards/` sẽ trống.
- Nút **Download ZIP** của GitHub **không** kèm nội dung submodule. Muốn có gói zip đầy đủ thì nén từ thư mục đã clone (mục 4.6).
- Repo tiêu chuẩn đang để private: máy nào clone skill Automation cũng cần quyền đọc repo `STV-Mechanical-Standard`.
- `config/site.local.json` nằm trong `.gitignore` của bộ tiêu chuẩn nên tạo file này trong `standards/config/` không làm submodule bị "dirty".

### Cách B – cài song song hai skill
Cài `tieu-chuan-co-khi` thành một skill độc lập cạnh skill Automation (cùng thư mục skills). Dùng khi muốn một bộ tiêu chuẩn phục vụ nhiều skill trên cùng máy. Nhược điểm: đường dẫn giữa hai skill phụ thuộc nơi cài, và phải tự giữ hai bên cùng phiên bản.

Không chép rời từng file .md sang skill Automation: sẽ lệch phiên bản và mất phần kiểm chứng. Không cài cùng lúc cả Cách A và Cách B trên một máy (agent sẽ thấy hai bản tiêu chuẩn có thể khác phiên bản).

## 3. Đoạn chèn vào SKILL.md của skill Automation

Chép nguyên khối dưới đây vào SKILL.md của skill Automation (Cách A). Với Cách B, thay `standards/` bằng đường dẫn tới thư mục skill `tieu-chuan-co-khi`.

```markdown
## Tiêu chuẩn kỹ thuật (bắt buộc) – STV Mechanical Standard
Đường dẫn dưới đây tính từ thư mục chứa file SKILL.md này.
- Mọi trị số dung sai, lắp ghép, nhám, GD&T, kích thước chi tiết tiêu chuẩn, quy ước bản vẽ TCVN
  và tính bền: tra theo `standards/SKILL.md` (đọc trước khi làm). Không lấy trị số từ trí nhớ,
  không ghi cứng trị số trong mã iLogic/macro.
- Trị số số học: chạy `python standards/scripts/<script>.py ... --json`
  (fit_lookup, geom_tol, thread_tol, design_calc; gear_w in văn bản) – xem `standards/INTEGRATION.md` §6.
- Đường dẫn template HSTK, layer, sheet format, ánh xạ khung tên: đọc `standards/config/site.local.json`.
  Chưa có file này thì báo người dùng chép từ `standards/config/site.example.json` và điền.
- Trị số có nhãn ⚠️ hoặc [KN], hoặc nội dung thuộc mục "Chưa có" của bộ tiêu chuẩn: báo rõ cho người dùng,
  không tự điền.
- Bản vẽ: góc chiếu thứ nhất (TCVN), dấu phẩy thập phân, mẫu HSTK của cơ quan.
- Trước khi xuất bản vẽ: chạy checklist `standards/references/C_trinh-bay-ban-ve/C10_checklist-kiem-tra-ban-ve.md`;
  còn mục "Không đạt" thì không xuất.
- Thứ tự ưu tiên khi mâu thuẫn: mẫu HSTK cơ quan → yêu cầu chức năng → STV Mechanical Standard → mặc định phần mềm.
- Phiên bản tiêu chuẩn tối thiểu: 1.1.0 (xem `standards/VERSION`).
```

**Skill đã có file tiêu chuẩn riêng** (SolidWorks/Inventor Automation đang dùng `references/tcvn_mechanical.md`): thay nội dung file đó bằng `standards/integration/tcvn_mechanical.md` và **giữ nguyên tên file**, để mọi chỗ đang trỏ tới nó (SKILL.md, subskill, validate_skill.py) tự chuyển sang STV. File thay thế viết tiếng Anh, không chứa trị số, chỉ phân quyền, thiết lập CAD và bảng chuyển hướng. Hướng dẫn từng bước, bảng đối chiếu nội dung cũ và câu lệnh giao việc cho agent: `integration/HUONG-DAN-AP-DUNG-ANTIGRAVITY.md`.

Bảng "bước tự động hóa → file tra" ở mục 5 nên đưa vào `references/` của skill Automation (dạng liên kết tới `standards/...`), không chép nội dung tiêu chuẩn.

## 4. Dùng trên Claude và Antigravity

### 4.1 Yêu cầu chung về định dạng (cho skill Automation)
- Frontmatter: `name` viết thường, chữ số và gạch ngang (ví dụ `inventor-automation`); nên trùng tên thư mục skill. `description` nói rõ skill làm gì và **khi nào dùng**; Claude giới hạn 1024 ký tự.
- Chỉ dùng **đường dẫn tương đối** tính từ thư mục skill. Đường dẫn của máy (template, thư viện vật liệu) để trong `config/site.local.json`.
- Không ghi tên công cụ kèm tiền tố riêng của nền tảng. Cùng một MCP server Inventor, tên công cụ mà Claude và Antigravity nhìn thấy có tiền tố khác nhau. Hãy mô tả theo tên gốc và chức năng, ví dụ "dùng công cụ MCP Inventor `revolve` để tạo khối tròn xoay".
- Nội dung dài để ở `references/` và chỉ dẫn "đọc file X khi làm việc Y". Cả hai nền tảng chỉ nạp tên + mô tả của skill lúc đầu, rồi mới đọc SKILL.md và file tham chiếu khi cần.

### 4.2 Nơi cài
| Nền tảng | Vị trí | Ghi chú |
|---|---|---|
| Antigravity – theo dự án | `<workspace-root>/.agents/skills/<thư-mục-skill>/` | Khuyến nghị. Vẫn đọc `.agent/skills/` (tên cũ); đọc cả `.agents/skills/` ở các thư mục cha tới gốc repo |
| Antigravity 2.0 (App) – toàn cục | `~/.gemini/config/skills/<thư-mục-skill>/` | |
| Antigravity IDE – toàn cục | `~/.gemini/antigravity/skills/<thư-mục-skill>/` | |
| Antigravity CLI – toàn cục | `~/.gemini/antigravity-cli/skills/<thư-mục-skill>/` | |
| Claude Code | `~/.claude/skills/<thư-mục-skill>/` hoặc `<dự án>/.claude/skills/<thư-mục-skill>/` | |
| Ứng dụng Claude (web/desktop) | Tải gói .zip lên mục Skills | Gói tạo theo 4.6 |

Trên Windows đã có báo lỗi Antigravity không nhận skill ở thư mục toàn cục. Nếu agent không thấy skill, đặt skill theo dự án trong `.agents/skills/`.

### 4.3 Đường dẫn khi chạy script
- Thư mục làm việc của agent là gốc workspace/dự án, **không phải** thư mục skill. Khi chạy script, agent ghép đường dẫn từ vị trí file SKILL.md, ví dụ `python "<thư mục skill>/standards/scripts/fit_lookup.py" 25 k6 --json`.
- Lệnh Python: `python` trên Windows (Antigravity, Claude Code chạy trên máy). Môi trường Linux (sandbox của ứng dụng Claude) dùng `python3`. Trị số dùng cho iLogic/MCP lấy từ khóa `"python"` trong `site.local.json`.
- Script chỉ cần Python 3.8+, không cần thư viện ngoài.

### 4.4 Skill lồng nhau
`standards/SKILL.md` được skill cha đọc **theo đường dẫn**. Không cần đăng ký bộ tiêu chuẩn thành skill riêng khi đã nhúng. Khi hỏi thẳng về tiêu chuẩn (không thao tác phần mềm), người dùng vẫn có thể nhắc "tra theo standards/SKILL.md".

### 4.5 Rule luôn bật (tùy chọn, Antigravity)
Antigravity có rule luôn áp dụng (`.agents/rules/` trong workspace hoặc `~/.gemini/GEMINI.md`). Muốn ép agent luôn tra tiêu chuẩn kể cả khi skill chưa được kích hoạt, thêm một rule ngắn:
```markdown
Khi tạo mô hình hoặc bản vẽ cơ khí: dung sai, lắp ghép, nhám, GD&T, chi tiết tiêu chuẩn và quy ước bản vẽ
phải tra theo STV Mechanical Standard (`.agents/skills/<thư-mục-skill>/standards/SKILL.md`). Không lấy trị số từ trí nhớ.
```
Claude không cần bước này. Nếu dùng Claude Code, có thể đặt câu tương tự trong `CLAUDE.md` của dự án.

### 4.6 Đóng gói .zip cho ứng dụng Claude
Nén **thư mục skill** (gốc zip là thư mục, bên trong có `SKILL.md`), từ bản đã clone kèm submodule. Bỏ `.git` và các file không cần. PowerShell:
```powershell
$src = "D:\...\inventor-automation-skill"
$tmp = "$env:TEMP\inventor-automation-skill"
robocopy $src $tmp /E /XD .git __pycache__ _test /XF *.pyc
Compress-Archive -Path $tmp -DestinationPath "$env:USERPROFILE\Desktop\inventor-automation-skill.zip" -Force
```
`site.local.json` chứa đường dẫn máy của anh. Giữ lại nếu gói chỉ dùng cho anh; bỏ ra (`/XF site.local.json`) nếu gửi người khác.

### 4.7 MCP Inventor trên hai nền tảng
Hai nền tảng dùng chung một MCP server tự build (Inventor 2021). Khai báo server trong phần cấu hình MCP của từng nền tảng. Skill chỉ mô tả *công cụ nào làm việc gì*, không mô tả cách cài MCP của nền tảng.

## 5. Ánh xạ bước tự động hóa → file tra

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

## 6. Giao diện dữ liệu cho mã tự động

Mọi script chạy bằng Python 3 thuần, đọc CSV trong `data/`. Thêm `--json` ở cuối lệnh → in **một dòng JSON**, mã hóa UTF-8; lỗi → `{"error": "..."}` và mã thoát 2.

| Lệnh | JSON trả về (đơn vị) |
|---|---|
| `fit_lookup.py 25 k6 --json` | `{"D":25,"cls":"k6","type":"truc","upper_um":15,"lower_um":2,"IT_um":13}` (µm) |
| `fit_lookup.py 40 H7/s6 --json` | `{"hole":{…},"shaft":{…},"Smax_um","Smin_um","Nmax_um","Nmin_um","kind"}` |
| `fit_lookup.py 40 IT7 --json` | `{"D":40,"grade":"IT7","IT_um":25}` |
| `geom_tol.py daohuongkinh 30 7 --json` | `{"kind","D","grade","tol_um":25}` (µm) |
| `thread_tol.py M10 6H/6g 15 --json` | `{"classes":[{"cls":"6H","D2":[min,max,ES,EI],"D1":[…]},{"cls":"6g","d2":[…],"dmaj":[…]}],"engagement":{"group","S_max","N_max"}}` (mm; ES/EI µm) |
| `gear_w.py 3 50` | văn bản: `zn`, `W` (mm) – gọi hàm `W(m, z, x, zn, alpha, beta)` khi cần số |
| `design_calc.py <lệnh> … --json` | dict kết quả (N, mm, MPa, N·mm) |

Gọi từ **iLogic (VB.NET)** – đọc đường dẫn skill và lệnh Python từ cấu hình, nhận kết quả UTF-8:
```vbnet
Dim skillDir As String = "<thư mục skill Automation>"      ' lấy từ cấu hình của skill Automation
Dim script As String = System.IO.Path.Combine(skillDir, "standards\scripts\fit_lookup.py")
Dim psi As New System.Diagnostics.ProcessStartInfo("python", """" & script & """ 25 k6 --json")
psi.UseShellExecute = False : psi.RedirectStandardOutput = True : psi.CreateNoWindow = True
psi.StandardOutputEncoding = System.Text.Encoding.UTF8
Dim p = System.Diagnostics.Process.Start(psi) : Dim js As String = p.StandardOutput.ReadToEnd() : p.WaitForExit()
If p.ExitCode <> 0 Then MessageBox.Show(js, "STV Mechanical Standard") : Return
' Đọc upper_um/lower_um từ js rồi gán: dim.Tolerance.SetToFits(...) hoặc SetToDeviation(upper/10000, lower/10000)  (đơn vị nội bộ cm)
```
Gọi từ **Python (MCP server tự build)**: `sys.path.insert(0, "<skill>/standards/scripts"); from fit_lookup import deviation, fit`.

Hiển thị trên bản vẽ dùng **dấu phẩy thập phân** (A01 §6.1). JSON dùng dấu chấm (cho máy đọc). Tham số dòng lệnh nhận cả dấu phẩy lẫn dấu chấm (`1,5` hoặc `1.5`).

## 7. Lưu ý API Inventor 2021 rút ra từ test (01/12/2026)
Chi tiết: `_sources/bien-ban-test-inventor-2026-12-01.md`.
1. `sketch_draw` của MCP: line và arc vẽ rời **không tạo profile kín**. Rãnh then/biên dạng có cung nên tạo bằng iLogic với `SketchPoints` dùng chung (`SketchLines.AddByTwoPoints(p1, p2)`, `SketchArcs.AddByCenterStartEndPoint`).
2. Phác thảo trên mặt **XZ: trục X của sketch ngược trục X mô hình**. Luôn kiểm bằng `sketch.SketchToModelSpace` trước khi đặt hình theo tọa độ mô hình.
3. Mã iLogic có Sub/Function phụ phải viết dạng `Sub Main() … End Sub`. Đã có một lần gọi treo 140 s – nên đặt timeout và kiểm `inventor_status` sau khi lỗi.
4. `Sheet.Centerlines.Add` với điểm trên tờ lỗi E_FAIL → vẽ đường tâm bằng `DrawingSketch` trên layer "Duong tam" (hoặc bổ sung công cụ centerline cho MCP dựa trên cạnh mô hình).
5. Hình cắt tạo bằng `AddSectionView` bị **khóa thẳng hàng** với hình gốc; `SectionDrawingView` không có `BreakAlignment` → cần công cụ MCP riêng cho mặt cắt rời (tìm thuộc tính/cách bỏ căn chỉnh trong API 2021 rồi đặt lại `Center`).
6. Template HSTK: ô vật liệu lấy tên vật liệu Inventor; ô khối lượng hiện dấu chấm; ô tên chi tiết không lấy *Description*; ô ký có tên mẫu → sửa template hoặc để iLogic ghi đè (S01 §0).

SolidWorks 2024: chưa test trên máy (S02 còn draft).

## 8. Quy tắc phối hợp
- Thứ tự ưu tiên khi mâu thuẫn: **mẫu HSTK/quy định cơ quan → yêu cầu chức năng → skill tiêu chuẩn → mặc định phần mềm** (Content Center, Toolbox, Design Accelerator).
- Skill Automation **phải hiển thị cho người dùng** mọi cờ ⚠️ và [KN] của trị số đã dùng.
- Không ghi cứng trị số tiêu chuẩn trong mã iLogic/macro – luôn gọi script để khi bộ tiêu chuẩn sửa lỗi thì mã tự đúng.
- Sau khi cập nhật bộ tiêu chuẩn: chạy `python tests/run_tests.py` (phải ĐẠT) trước khi dùng.

## 9. Phiên bản
- `VERSION` theo dạng MAJOR.MINOR.PATCH. MAJOR đổi khi đổi tên file/cột CSV/khóa JSON (skill Automation phải sửa theo); MINOR khi thêm file/dữ liệu; PATCH khi sửa trị số, lỗi chữ.
- Mỗi bản phát hành có tag git `vX.Y.Z`; skill Automation khóa submodule ở tag và ghi "phiên bản tiêu chuẩn tối thiểu" trong SKILL.md.
- Nhật ký: `_sources/changelog.md`.

## 10. Checklist tích hợp cho skill Automation
1. Thêm submodule `standards/` và khóa tag (mục 2).
2. Chèn khối "Tiêu chuẩn kỹ thuật (bắt buộc)" vào SKILL.md (mục 3); skill đã có `references/tcvn_mechanical.md` thì thay bằng `standards/integration/tcvn_mechanical.md`.
3. Kiểm frontmatter của skill Automation (mục 4.1); thay đường dẫn tuyệt đối và tên công cụ có tiền tố nền tảng.
4. Tạo `standards/config/site.local.json` từ `site.example.json` trên mỗi máy.
5. Chạy `python standards/tests/run_tests.py` → ĐẠT.
6. Thử trên từng nền tảng: hỏi "lắp ghép ổ bi 6205 lên trục Ø25" → agent phải mở A06 và chạy `fit_lookup.py` thay vì trả lời theo trí nhớ.
7. Commit, push; khi phát hành skill Automation thì gắn tag riêng cho nó.
