# tieu-chuan-co-khi – Bộ tiêu chuẩn kỹ thuật cơ khí (TCVN/ISO) cho Claude

Skill tri thức cho thiết kế cơ khí: dung sai lắp ghép, dung sai hình học, nhám, trình bày bản vẽ TCVN, chi tiết tiêu chuẩn, tính bền sơ bộ (Shigley/AGMA), nguyên tắc kết cấu (Orlop), vật liệu. Dùng kèm skill **Inventor Automation** và **SolidWorks Automation** – xem [INTEGRATION.md](INTEGRATION.md).

Phiên bản: xem `VERSION`. Nhật ký thay đổi: `_sources/changelog.md`. Nguồn và giới hạn chia sẻ: [NOTICE.md](NOTICE.md).

## Cấu trúc
```
SKILL.md          Điểm vào cho Claude: quy tắc bắt buộc, bảng tra nhanh, công cụ
INTEGRATION.md    Hợp đồng tích hợp với skill Inventor/SolidWorks Automation, API --json
NOTICE.md         Nguồn tài liệu, bản quyền, giới hạn chia sẻ
VERSION           Số phiên bản
references/       43 file .md theo nhóm A (dung sai) · B (hình học, nhám) · C (bản vẽ) · D (tra cứu chi tiết) · E (nguyên lý thiết kế) · F (vật liệu) · S (phần mềm)
data/             23 file CSV, mỗi dòng có cột nguồn
scripts/          fit_lookup.py · geom_tol.py · thread_tol.py · gear_w.py · design_calc.py (Python 3 thuần, có --json)
config/           site.example.json – mẫu cấu hình máy (đường dẫn template, ánh xạ khung tên); site.local.json không đưa lên Git
tests/            run_tests.py – bộ kiểm tự chứa
_sources/         Biên bản kiểm chứng, biên bản test, changelog, verify_all.py
```

## Cài đặt
- **Claude (ứng dụng):** nén thư mục thành .zip và tải lên mục Skills.
- **Claude Code:** chép thư mục vào `~/.claude/skills/tieu-chuan-co-khi/` (hoặc `.claude/skills/` của dự án).
- **Nhúng vào skill Automation:** `git submodule add <url> standards` (INTEGRATION.md §2).
- Yêu cầu: Python 3.8+ để chạy script; không cần thư viện ngoài.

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
3. Không đưa tài liệu nguồn (PDF, ảnh, bản trích) vào kho.
