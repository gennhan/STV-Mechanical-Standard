# Hướng dẫn sử dụng – STV Mechanical Standard

Tài liệu cho người dùng cuối: kỹ sư thiết kế làm việc với Claude hoặc Antigravity. Người xây dựng skill Automation đọc thêm [INTEGRATION.md](INTEGRATION.md).

## 1. Bộ này làm gì
- Trả lời **giá trị nào, theo tiêu chuẩn nào** cho thiết kế cơ khí: dung sai lắp ghép, dung sai hình học, nhám, trình bày bản vẽ theo TCVN, kích thước chi tiết tiêu chuẩn, tính bền sơ bộ (Shigley/AGMA), nguyên tắc kết cấu (Orlop), vật liệu.
- Mỗi trị số đều có nguồn (sách + trang), hoặc được gắn nhãn khi là kinh nghiệm hay còn nghi vấn.
- Có script Python để tra số chính xác, thay vì để AI nhớ số.

Bộ này **không** thao tác phần mềm. Dựng mô hình, ra bản vẽ trong Inventor/SolidWorks là việc của skill **Inventor Automation** / **SolidWorks Automation**; hai skill đó gọi bộ tiêu chuẩn này để lấy trị số.

## 2. Cài đặt nhanh
| Bạn dùng | Làm thế này |
|---|---|
| Skill Inventor/SolidWorks Automation | Không cần cài riêng: bộ tiêu chuẩn đã nhúng trong thư mục `standards/` của skill đó |
| Antigravity, chỉ cần tra tiêu chuẩn | Chép thư mục vào `<workspace>/.agents/skills/tieu-chuan-co-khi/` |
| Claude Code | Chép thư mục vào `~/.claude/skills/tieu-chuan-co-khi/` |
| Ứng dụng Claude (web/desktop) | Nén thư mục thành .zip, tải lên mục Skills |

Chi tiết từng nền tảng, vị trí toàn cục và lỗi đã biết: INTEGRATION.md §4.
Yêu cầu: Python 3.8+ (không cần thư viện ngoài) nếu muốn chạy script.

## 3. Cách hỏi
Hỏi bằng tiếng Việt, nêu rõ kích thước, chức năng và điều kiện làm việc. Agent sẽ mở file tham chiếu phù hợp và chạy script khi cần số. Ví dụ:

| Bạn muốn | Câu hỏi mẫu | Agent sẽ dùng |
|---|---|---|
| Chọn lắp ghép | "Chọn lắp ghép bánh răng lên trục Ø40, truyền mômen bằng then, có tháo lắp định kỳ" | A04, A07, `fit_lookup.py` |
| Lắp ổ lăn | "Ổ 6205 lắp trên trục quay, vòng ngoài đứng yên – dung sai trục và lỗ thân hộp?" | A06, D06, `fit_lookup.py` |
| Tra sai lệch | "Ø40H7/g6 có độ hở bao nhiêu?" | `fit_lookup.py 40 H7/g6` |
| GD&T | "Độ đảo hướng kính cổ trục Ø30 lắp ổ, cấp 7 là bao nhiêu?" | B01, B02, `geom_tol.py` |
| Nhám | "Ra cho bề mặt lắp ổ lăn và mặt tì vai trục?" | B03, A06 |
| Ren | "Giới hạn d2 của M10 6g, chiều dài vặn 15 mm" | A09, `thread_tol.py` |
| Chi tiết tiêu chuẩn | "Kích thước lỗ khoét trụ cho vít M8 ISO 4762" | D02 |
| Bản vẽ | "Khung tên, chữ, nét vẽ cho bản vẽ chi tiết A3 theo TCVN" | C01, C02 |
| Yêu cầu kỹ thuật | "Viết yêu cầu kỹ thuật cho trục thép C45 tôi cải thiện" | C08, F01 |
| Tính bền | "Kiểm bền mỏi trục: Mmax = …, T = …, vật liệu …" | E02, E03, `design_calc.py` |
| Kiểm bản vẽ | "Kiểm bản vẽ này theo checklist trước khi xuất" | C10 |

Khi làm việc với skill Automation, chỉ cần giao việc bình thường ("dựng trục theo bản phác, ra bản vẽ chi tiết A3"). Skill Automation tự gọi bộ tiêu chuẩn ở các bước ghi dung sai, nhám, khung tên, yêu cầu kỹ thuật và kiểm tra.

Tính bền: bạn phải cung cấp tải trọng thực. Agent không tự giả định tải.

## 4. Đọc kết quả
| Thấy | Nghĩa là | Bạn nên |
|---|---|---|
| Trích nguồn (sách + trang, số bảng) | Trị số lấy từ tài liệu nguồn đã kiểm chứng | Dùng được |
| **[KN]** | Kinh nghiệm thông dụng, không trích từ tài liệu nguồn | Dùng như khuyến nghị; xem lại nếu là chi tiết quan trọng |
| **⚠️** | Trị số còn nghi vấn | Kiểm lại bằng catalog/tiêu chuẩn gốc trước khi dùng |
| "Chưa có" | Bộ tiêu chuẩn chưa chứa nội dung này | Dùng catalog, Content Center/Toolbox hoặc tài liệu khác; agent không được tự bịa |
| `draft` (S01, S02) | Đường dẫn menu phần mềm chưa xác minh trên máy | Đối chiếu với giao diện thật |

Quy ước bản vẽ mặc định: **góc chiếu thứ nhất (TCVN)**, đơn vị mm, **dấu phẩy thập phân**. Mẫu HSTK của cơ quan luôn được ưu tiên hơn đề xuất của bộ tiêu chuẩn.

## 5. Dùng script trực tiếp
Chạy trong thư mục bộ tiêu chuẩn (hoặc `standards/` của skill Automation). Tham số nhận cả `1,5` lẫn `1.5`.

```
$ python scripts/fit_lookup.py 40 H7/g6
Ø40H7  sai lệch trên +0,025 / dưới 0 mm  (IT = 25 µm)  →  giới hạn 40,0000 … 40,0250 mm
Ø40g6  sai lệch trên -0,009 / dưới -0,025 mm  (IT = 16 µm)  →  giới hạn 39,9750 … 39,9910 mm
Lắp ghép Ø40 H7/g6: Lắp lỏng (có độ hở)
  Độ hở: Smax = 50 µm ; Smin = 9 µm

$ python scripts/geom_tol.py daohuongkinh 30 7
Dung sai daohuongkinh, kích thước 30 mm, cấp 7: 25 µm = 0,025 mm

$ python scripts/thread_tol.py M10 6H/6g 15        # giới hạn D2, D1, d2, d; nhóm chiều dài vặn
$ python scripts/gear_w.py 3 50
m = 3, z = 50, x = 0, α = 20°, β = 0° → zn = 6, W = 50,8110 mm

$ python scripts/design_calc.py se 690 cat 32
Se = 236,1; Sep = 345; ka = 0,7978; kb = 0,8577; kc = 1; kd = 1; ke = 1; kf = 1 (MPa)
```
- Chạy script không kèm tham số để xem cú pháp đầy đủ (`design_calc.py` liệt kê: se, shaft_d, shaft_n, key, bolt, press_fit, gear, spring, fe, c10, bearing).
- Thêm `--json` để nhận một dòng JSON cho iLogic/macro/MCP (INTEGRATION.md §6).
- Đơn vị: dung sai µm; kích thước mm; tính bền N, mm, MPa, N·mm.

## 6. Quy trình mẫu: trục hộp giảm tốc → bản vẽ chi tiết
1. **Kết cấu:** bố trí bậc trục, vai, góc lượn, rãnh thoát dao, lỗ tâm (E03, E10, D07).
2. **Tính bền sơ bộ:** đưa mômen uốn, xoắn, vật liệu → `design_calc.py se`, `shaft_d`/`shaft_n` (E02, E03, F01).
3. **Chọn ổ và lắp ghép:** cỡ ổ (D06, E06), dung sai cổ trục (A06), then và rãnh then (A07, D03).
4. **Dựng mô hình** bằng skill Inventor/SolidWorks Automation.
5. **Ghi trên bản vẽ:** dung sai kích thước (`fit_lookup.py`), GD&T (`geom_tol.py`), nhám (B03), ren (C05), yêu cầu kỹ thuật (C08), khung tên (C01).
6. **Kiểm tra:** checklist C10; còn mục "Không đạt" thì sửa rồi mới xuất.

## 7. Cấu hình máy (`config/site.local.json`)
Chép `config/site.example.json` thành `config/site.local.json` rồi điền: đường dẫn template chi tiết và template HSTK, drafting standard, sheet format, tên layer, ánh xạ ô khung tên, lệnh Python. File này **không** đưa lên Git (đã có trong `.gitignore`). Skill Automation đọc file này; bộ tiêu chuẩn không ghi cứng đường dẫn máy.

## 8. Cập nhật và kiểm tra
- Bản độc lập: `git pull` trong thư mục bộ tiêu chuẩn.
- Bản nhúng trong skill Automation: nâng tag submodule (INTEGRATION.md §2).
- Sau mỗi lần cập nhật: `python tests/run_tests.py` → phải in **KẾT QUẢ: ĐẠT**.
- Phát hiện trị số sai: ghi lại kích thước, cấp, kết quả script và trang tài liệu đối chiếu, rồi sửa theo quy tắc đóng góp trong README.md.

## 9. Giới hạn
- Tính bền là **sơ bộ** theo Shigley/AGMA; không thay quy phạm chuyên ngành (bình chịu áp lực, thiết bị nâng, kết cấu thép xây dựng).
- Danh sách nội dung chưa có (then hoa thân khai, ren hình thang, ISO 6336, ổ đũa côn…): mục "Chưa có" trong SKILL.md.
- Tài liệu nguồn có bản quyền của tác giả/nhà xuất bản: chỉ dùng nội bộ, xem NOTICE.md.
