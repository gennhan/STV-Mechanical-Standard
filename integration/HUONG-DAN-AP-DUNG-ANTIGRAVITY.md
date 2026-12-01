# Áp dụng STV Mechanical Standard vào SolidWorks / Inventor Automation Skill (Antigravity)

Tài liệu bàn giao cho người (hoặc agent Antigravity) đang phát triển hai skill:
- `D:\Antigravity\CAD-CAM-CAE\Solidworks-Automation\solidworks-automation-skill` (đã hoàn thiện)
- `D:\Antigravity\CAD-CAM-CAE\Inventor-Automation\inventor-automation-skill` (đang xây lại theo chức năng skill SolidWorks)

Hai thư mục trên được **đọc** ngày 01/12/2026 để lập tài liệu này; không file nào trong đó bị sửa. Mọi thay đổi bên dưới do bên Antigravity tự thực hiện.

## 1. Hiện trạng
- Cả hai skill dùng **một file tiêu chuẩn duy nhất**: `references/tcvn_mechanical.md` (12,7 KB, tiếng Anh). Bản của Inventor là bản sao y bản SolidWorks, vẫn còn chữ "SolidWorks" trong tiêu đề mục 1 và các quy tắc ghi chú.
- Nhiều nơi trỏ tới file này nên **phải giữ nguyên tên file**:
  - SolidWorks: `SKILL.md` (mục Engineering Standards Priority, bảng tra, bước 10, Mechanical Drawing Baseline), `subskills/solidworks-engineering-drawing/` (SKILL.md, README.md, references/drawing.md, native-gdt.md), `subskills/autocad-automation/` (SKILL.md, references/engineering-patterns.md), `subskills/solidworks-threaded-holes/references/threaded-hole-roadmap.md`.
  - Inventor: `SKILL.md` (§1, bảng tra, bước tạo bản vẽ, mục tham chiếu), `references/clone_port_map.md`, `references/inventor-api-matrix.md`, và `scripts/validate_skill.py` (bắt buộc file tồn tại).
- File cũ ghi sẵn trị số và mã tiêu chuẩn mà không có nguồn. Đối chiếu với bộ STV (đã kiểm chứng theo sách, có trang) thấy các điểm lệch ở mục 2.

## 2. Đối chiếu `tcvn_mechanical.md` cũ với STV Mechanical Standard

| Nội dung trong file cũ | Theo STV | Mức |
|---|---|---|
| Rãnh then trên trục `N9` hoặc `JS9` (lắp nhẹ/trượt); rãnh bạc `JS9` hoặc `P9` | A07: tự do – trục H9 / bạc D10; bình thường – trục N9 / bạc JS9; chặt – trục P9 / bạc P9 | **Sai** |
| `H7/k6` cho vòng trong ổ lăn | Vòng ổ có miền dung sai riêng; chỉ chọn miền dung sai trục/lỗ thân hộp theo A06 | **Sai khái niệm** |
| Ghi dung sai `Ø40 H7 (+0.025 / 0)` | Dấu phẩy thập phân; cách ghi theo A01 §6 | Sai quy ước VN |
| Nhám chung `Ra 6.3 (Ra 1.6, Ra 0.8)` | B03 (TCVN 5707): `6,3 (√)` góc trên phải; dạng `Ra 6,3` chỉ khi template theo ISO 1302:2002 | Lệch quy ước |
| Ngõng ổ lăn `Ra 0.8` cố định | A06 §6: theo cấp chính xác ổ và đường kính (ví dụ Ø25k6 cấp 0: Ra ≤ 1,25) | Lệch |
| Chữ kích thước mặc định 3,5 mm (A3/A4) | Template cơ quan Inventor: chữ 2,5 mm (S01 §0); quy tắc: theo template | Lệch template |
| Lề 20/10 mm, khung tên tối đa 180 mm là bắt buộc | C01: TCVN 3821-83 (lề 20/5, khung tên 185 × 55) và ISO 5457 (20/10) – theo template cơ quan | Lệch |
| Ghi chú dung sai chung `TCVN 2263-1-mK` | Mã không có trong nguồn STV; A05: `Dung sai chung theo ISO 2768-mK.` | Mã chưa có nguồn |
| Biểu diễn ren `TCVN 5909:1995`; chuẩn `TCVN 5907:2007` | C05: biểu diễn ren TCVN 5907:1995 (≈ ISO 6410-1); B01: TCVN 5906:1995 | Mã lệch |
| Các mã TCVN 7285/7286/7284-0:2003, 7583-1:2006, 8-20/24/30/40/50, 3821:2008, 3824:2008, 5906:2007, 5707:2007, 12251:2018, 3734:1989, 7472:2005, 7296:2003, 1916:1995, 2254, 7290, 2263 | Nguồn STV ghi phiên bản cũ hơn hoặc số ISO | Chưa có nguồn – cần xác minh |
| Cấp chất lượng mối hàn ISO 5817, dung sai chung kết cấu hàn ISO 13920 | STV chưa có | Ghi "Chưa có" |
| Các mục đúng: góc chiếu thứ nhất, mm, dấu phẩy, tỉ số nét 2:1, nhóm nét 0,5 / 0,7, hệ lỗ ưu tiên, ren 6H/6g, ký hiệu hàn ISO 2553 (nét liền/nét đứt, `a`, `z`, z = a·√2), các chi tiết không cắt dọc, nhám ghi chung góc trên phải | Khớp STV (C02, C03, A01, A04, A09, C06, B03) | Đúng |

## 3. Phương án
1. Nhúng STV Mechanical Standard làm submodule `standards/` ở gốc mỗi skill, khóa tag `v1.1.0`.
2. **Thay nội dung** `references/tcvn_mechanical.md` bằng file `standards/integration/tcvn_mechanical.md` (giữ nguyên tên file). File mới không chứa trị số, chỉ phân quyền, thiết lập CAD và bảng chuyển hướng sang STV. Nhờ vậy mọi chỗ đang trỏ tới `tcvn_mechanical.md` (SKILL.md, subskill, validate_skill.py) **tự động** dùng STV mà không phải sửa từng nơi.
3. Sửa vài dòng trong SKILL.md để nêu rõ STV là nguồn trị số (mục 4, 5).
4. Từ nay trị số chỉ sửa ở repo STV, rồi nâng tag submodule.

Tại sao không chép file STV vào skill: sẽ có hai bản lệch nhau, mất phần kiểm chứng; nâng phiên bản phải chép lại.

## 4. Các bước cho SolidWorks Automation Skill
Git Bash, đứng ở `solidworks-automation-skill`:
```bash
git submodule add https://github.com/gennhan/STV-Mechanical-Standard.git standards
cd standards && git checkout v1.1.0 && cd ..
cp standards/integration/tcvn_mechanical.md references/tcvn_mechanical.md
python standards/tests/run_tests.py
```
Sửa `SKILL.md` (tiếng Anh, theo quy ước repo):
- Dòng **Mandatory Reference Loading** (mục Engineering Standards Priority) → `Always load references/tcvn_mechanical.md, which routes to standards/SKILL.md (STV Mechanical Standard, git submodule), before creating, configuring, or checking any 2D drawing, limit/fit, GD&T, surface roughness, thread, standard part, or weldment. Take every numeric value from STV files or scripts (python standards/scripts/<script>.py ... --json); never from memory.`
- Thêm một dòng vào mục đó: `Surface every [KN] / ⚠️ value and every "Chưa có" topic of STV to the user. Priority: company template → functional requirement → STV → SolidWorks defaults/Toolbox.`
- Bảng tra (dòng "TCVN / Vietnamese mechanical standards"): cột reference đổi thành `references/tcvn_mechanical.md`, `standards/SKILL.md`.
- Không cần sửa subskill: chúng trỏ tới `references/tcvn_mechanical.md` của skill gốc.

Kiểm thêm:
- `scripts/validate_skill.py`: thêm `"standards/SKILL.md"` vào `REQUIRED_FILES` để phát hiện khi clone thiếu submodule.
- `.github/workflows/*.yml`: các bước `actions/checkout` thêm `with: submodules: recursive`. Repo STV đang private nên cần token có quyền đọc repo đó (secret), nếu không CI sẽ không có `standards/`.
- `scripts/design_rule_check.py` (`RULE_CLAUSES`): bản SolidWorks còn ghi mã `GB/T …` cho các luật DRC, trái chính sách "GB/T chỉ tham khảo". Nên đổi sang mã ISO như bản Inventor, chỉnh theo bảng ở mục 5.
- Gói `.mcpb`: `standards/` sẽ được đóng gói. Có thể thêm `standards/_sources/` vào `.mcpbignore` để gói nhẹ hơn (không ảnh hưởng chạy).

## 5. Các bước cho Inventor Automation Skill
Giống mục 4 (submodule, chép file, sửa SKILL.md §1 và bảng tra, validate_skill.py, workflow CI nếu có). Thêm:
- `references/inventor-api-matrix.md` (dòng nói "prefer `ISO.idw` / `ISO.dwg`"): trái với `references/company_template_vba_spec.md` (đã đánh dấu `ISO.idw` lỗi thời, template chuẩn là `TTCN-Arial - Inventor 2021.idw`, standard `TCVN`). Sửa thành: dùng template cơ quan; `ISO.idw` chỉ là phương án dự phòng khi không tìm thấy template, và phải báo người dùng.
- `scripts/design_rule_check.py` (`RULE_CLAUSES`) – đối chiếu mã TCVN với `tieu_chuan` của STV:

  | Luật | Đang ghi | Theo STV |
  |---|---|---|
  | DRC-HOLE-003, DRC-HOLE-006 (chiều dài vặn ren) | `ISO 261 / ISO 965 (TCVN 2248)` | Chiều dài vặn thuộc dung sai ren: `ISO 965 (TCVN 1917-93)` – A09. TCVN 2248-77 là prôfin ren (D01) |
  | DRC-REL-003 (BOM khớp chi tiết) | `ISO 7573 (TCVN 3821)` | Bảng kê: `ISO 7573 (TCVN 3824:1983)` – C09. TCVN 3821-83 là khung tên |
  | DRC-DRW-001, DRC-REL-002 | `ISO 129-1 (TCVN 5705)` | Khớp C04 (TCVN 5705:1993) |
  | DRC-DRW-002 | `ISO 286-1 (TCVN 2244)` | Khớp A01 (TCVN 2244:1999) |
  | DRC-REL-001 | `ISO 1101 / ISO 5459 (TCVN 5906)` | Khớp B01 (TCVN 5906:1995) |

- Quy định "Cross-Repo Isolation" của skill Inventor vẫn được giữ: submodule nằm **trong** repo Inventor. Quy định "100% technical English / zero CJK": nội dung STV là tiếng Việt (không phải CJK); file `tcvn_mechanical.md` mới viết tiếng Anh.
- Script STV chỉ dùng thư viện chuẩn Python, chạy được bằng `.\.venv\Scripts\python.exe` của skill.

Ghi nhận cho STV (bên STV sẽ bổ sung, bên skill không tự điền): bộ 12 template vật liệu cơ quan có 65Mn, nhôm 5052-T651, 6061-T651, LCuZn20 – STV F01 / `material_props.csv` **chưa có** cơ tính các mác này; C45, CT38, 40Cr, 40CrMo, SUS 304 mới có ở mức đối chiếu [KN] hoặc một phần.

## 6. Kiểm tra sau khi áp dụng (mỗi skill)
1. `python standards/tests/run_tests.py` → **KẾT QUẢ: ĐẠT**.
2. `python scripts/validate_skill.py` → không thiếu file.
3. Bộ test của skill (pytest) chạy như trước.
4. Hỏi thử agent: "Rãnh then trục Ø40 lắp bánh răng, kiểu bình thường – ghi dung sai chiều rộng rãnh trên trục và trên bạc". Kết quả đúng: agent mở A07/D03, chạy `fit_lookup.py 12 N9` và `fit_lookup.py 12 JS9` (b = 12 cho trục Ø40 theo D03), ghi dấu phẩy thập phân. Nếu agent trả `JS9` cho trục "lắp trượt" là vẫn đang đọc nội dung cũ.

## 7. Câu lệnh giao việc cho agent Antigravity (dán nguyên văn)
```text
Áp dụng STV Mechanical Standard v1.1.0 vào skill này theo tài liệu
standards/integration/HUONG-DAN-AP-DUNG-ANTIGRAVITY.md (sau khi thêm submodule):
1) git submodule add https://github.com/gennhan/STV-Mechanical-Standard.git standards ; checkout tag v1.1.0.
2) Thay nội dung references/tcvn_mechanical.md bằng standards/integration/tcvn_mechanical.md (giữ tên file).
3) Sửa SKILL.md theo mục 4 (và mục 5 nếu là skill Inventor); viết bằng tiếng Anh theo quy ước repo.
4) Thêm "standards/SKILL.md" vào REQUIRED_FILES của scripts/validate_skill.py; thêm submodules: recursive cho actions/checkout.
5) Chỉnh RULE_CLAUSES trong scripts/design_rule_check.py theo bảng mục 5.
6) Không sửa file nào trong thư mục standards/. Không chép trị số tiêu chuẩn vào code hay references của skill.
7) Chạy: python standards/tests/run_tests.py ; python scripts/validate_skill.py ; pytest. Báo kết quả và danh sách file đã sửa.
```
