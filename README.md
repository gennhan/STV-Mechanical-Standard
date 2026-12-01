# STV Mechanical Standard V1.1.0 – Bộ tiêu chuẩn kỹ thuật cơ khí (TCVN/ISO) cho Claude/Antigravity (Nội bộ STV)

Skill tri thức cho thiết kế cơ khí: dung sai lắp ghép, dung sai hình học, nhám, trình bày bản vẽ TCVN, chi tiết tiêu chuẩn, tính bền sơ bộ (Shigley/AGMA), nguyên tắc kết cấu (Orlop), vật liệu. Dùng kèm skill **Inventor Automation** và **SolidWorks Automation**.

Viết theo định dạng Agent Skills (thư mục + `SKILL.md`), nên cùng một thư mục chạy được trên **Claude** (ứng dụng, Claude Code) và **Google Antigravity** (App, IDE, CLI).

- Người dùng: [HUONG-DAN-SU-DUNG.md](HUONG-DAN-SU-DUNG.md)
- Người xây dựng skill Automation: [INTEGRATION.md](INTEGRATION.md); áp dụng cụ thể cho hai skill trên Antigravity: [integration/HUONG-DAN-AP-DUNG-ANTIGRAVITY.md](integration/HUONG-DAN-AP-DUNG-ANTIGRAVITY.md)
- Nguồn tài liệu và giới hạn chia sẻ: [NOTICE.md](NOTICE.md)
- Phiên bản: `VERSION`; nhật ký thay đổi: `_sources/changelog.md`

## Cấu trúc
```
SKILL.md              Điểm vào cho agent: quy tắc bắt buộc, bảng tra nhanh, công cụ
HUONG-DAN-SU-DUNG.md  Hướng dẫn sử dụng cho kỹ sư (cách hỏi, đọc nhãn, script, quy trình mẫu)
INTEGRATION.md        Tích hợp với skill Inventor/SolidWorks Automation trên Claude và Antigravity, API --json
integration/          tcvn_mechanical.md (file thay thế cho skill SolidWorks/Inventor Automation) · HUONG-DAN-AP-DUNG-ANTIGRAVITY.md
NOTICE.md             Nguồn tài liệu, bản quyền, giới hạn chia sẻ
VERSION               Số phiên bản
references/           43 file .md theo nhóm A (dung sai) · B (hình học, nhám) · C (bản vẽ) · D (tra cứu chi tiết) · E (nguyên lý thiết kế) · F (vật liệu) · S (phần mềm)
data/                 23 file CSV, mỗi dòng có cột nguồn
scripts/              fit_lookup.py · geom_tol.py · thread_tol.py · gear_w.py · design_calc.py (Python 3 thuần, có --json)
config/               site.example.json – mẫu cấu hình máy (đường dẫn template, ánh xạ khung tên); site.local.json không đưa lên Git
tests/                run_tests.py – bộ kiểm tự chứa
_sources/             Biên bản kiểm chứng, biên bản test, changelog, verify_all.py
```

## Cài đặt
| Cách dùng | Vị trí |
|---|---|
| **Nhúng vào skill Automation (khuyến nghị)** | `git submodule add https://github.com/gennhan/STV-Mechanical-Standard.git standards`, khóa tag – INTEGRATION.md §2 |
| Antigravity – theo dự án | `<workspace>/.agents/skills/tieu-chuan-co-khi/` |
| Antigravity – toàn cục | App: `~/.gemini/config/skills/` · IDE: `~/.gemini/antigravity/skills/` · CLI: `~/.gemini/antigravity-cli/skills/` |
| Claude Code | `~/.claude/skills/tieu-chuan-co-khi/` hoặc `.claude/skills/` của dự án |
| Ứng dụng Claude | Nén thư mục thành .zip, tải lên mục Skills |

Yêu cầu: Python 3.8+ để chạy script; không cần thư viện ngoài. Trên Windows, nếu Antigravity không nhận skill toàn cục, đặt skill theo dự án (INTEGRATION.md §4.2).

## Dùng nhanh
```
python scripts/fit_lookup.py 40 H7/g6
python scripts/fit_lookup.py 25 k6 --json
python scripts/thread_tol.py M10 6H/6g 15
python scripts/geom_tol.py daohuongkinh 30 7
python scripts/gear_w.py 3 50
python scripts/design_calc.py            # in toàn bộ cú pháp tính bền
```

## Kiểm tra
```
python tests/run_tests.py                                   # tự chứa – phải ĐẠT
python _sources/verify_all.py scripts <thư mục _khao-sat>    # kiểm đầy đủ với bản trích nguồn (chỉ trên máy có tài liệu)
```

## Quy tắc đóng góp
1. Mỗi file `references/` có frontmatter `id, title, nguon, trang_thai, tu_khoa`; mỗi trị số có nguồn (sách + trang) hoặc nhãn [KN]; trị số nghi vấn gắn ⚠️.
2. Sửa CSV → chạy `tests/run_tests.py`; thêm file → cập nhật bảng tra nhanh trong SKILL.md, sinh lại `references/00_index.md`, ghi changelog, tăng VERSION.
3. Phát hành: tăng `VERSION`, ghi changelog, commit, gắn tag `vX.Y.Z` và push tag – skill Automation khóa submodule theo tag.
4. Không đưa tài liệu nguồn (PDF, ảnh, bản trích) vào kho.
