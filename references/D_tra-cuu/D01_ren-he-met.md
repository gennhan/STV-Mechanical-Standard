---
id: D01
title: Ren hệ mét ISO – đường kính, bước ren lớn/nhỏ, d2, d3, D1, diện tích ứng suất As, đường kính khoan lỗ ren
nhom: D – Tra cứu kích thước tiêu chuẩn
tieu_chuan: TCVN 2247-77 (đường kính và bước ren ≈ ISO 261), TCVN 2248-77 (prôfin ≈ ISO 68-1), ISO 724 (kích thước cơ bản)
nguon:
  - "VK1: Vẽ kỹ thuật cơ khí T1, Phụ lục Bảng PL-1 (TCVN 2247-77), tr.140 – đã đối chiếu ảnh 200 dpi"
  - "Shigley's Mechanical Engineering Design, Table 8-1 (M1,6…M100, bước lớn/nhỏ, At, Ar; công thức dr = d − 1,226869P, dp = d − 0,649519P)"
  - "Dữ liệu máy đọc: data/metric_thread.csv"
phien_ban: 2026-12 (Đợt 2)
trang_thai: verified ⚠️ ren dãy 3 cỡ (32), 35 khác ISO 261
tu_khoa: [ren hệ mét, M, bước ren, bước lớn, bước nhỏ, đường kính trung bình, đường kính chân ren, diện tích ứng suất, mũi khoan lỗ ren, tarô, ISO 261, TCVN 2247]
---

# D01 – Ren hệ mét ISO

## 1. Công thức (prôfin cơ bản ISO 68-1, H = 0,866025P)
| Đại lượng | Công thức | Nguồn |
|---|---|---|
| Đường kính trung bình | **d2 = D2 = d − 0,649519·P** | Shigley T8-1 |
| Đường kính chân ren ngoài (tính bền) | **d3 = d − 1,226869·P** | Shigley T8-1 |
| Đường kính đỉnh ren trong (lỗ) | **D1 = d − 1,082532·P** | ISO 724 **[KN]** (= d − 1,25H) |
| Diện tích ứng suất kéo | **As = (π/4)·((d2 + d3)/2)²** | Shigley T8-1 (sai khác < 1 % so với At trong bảng – đã kiểm bằng script) |

## 2. Chọn đường kính và bước
- Ưu tiên **dãy 1**, rồi dãy 2, cuối cùng dãy 3. **Tránh** đường kính và bước trong ngoặc (VK1 PL-1, chú thích 1–2).
- **Bước lớn** là mặc định: **không ghi** trong ký hiệu (`M12`). Bước nhỏ phải ghi (`M12×1,5`) (C05 §4).
- Dãy 3 (5,5; 9; 11; 15; 17; 25; 26; 28; 32; 35; 38; 40; 50; 55; 58; 62; 65) có trong CSV, **không dùng cho thiết kế mới**. ⚠️ Hàng (32) và 35 của bản scan VK1 có bước nhỏ khác ISO 261 (VK1: (32) chỉ 1,5; 35 có 2 và 1,5) – nếu cần cỡ này phải tra lại tiêu chuẩn.

## 3. Bảng dãy 1 và 2 (mm)
Bước lớn và bước nhỏ theo VK1 PL-1 (M1,6–M3,5 theo Shigley T8-1). d2, d3, D1, As tính bằng công thức §1 cho **bước lớn**.

| d | Dãy | P bước lớn | P bước nhỏ | d2 | d3 (ren ngoài) | D1 (ren trong) | As (mm²) | d − P (khoan) [KN] |
|---|---|---|---|---|---|---|---|---|
| M1,6 | 1 | 0,35 | – | 1,373 | 1,171 | 1,221 | 1,27 | 1,25 |
| M2 | 1 | 0,4 | – | 1,74 | 1,509 | 1,567 | 2,07 | 1,6 |
| M2,5 | 1 | 0,45 | – | 2,208 | 1,948 | 2,013 | 3,39 | 2,05 |
| M3 | 1 | 0,5 | – | 2,675 | 2,387 | 2,459 | 5,03 | 2,5 |
| M3,5 | 2 | 0,6 | – | 3,11 | 2,764 | 2,85 | 6,78 | 2,9 |
| M4 | 1 | 0,7 | 0,5 | 3,545 | 3,141 | 3,242 | 8,78 | 3,3 |
| M4,5 | 2 | (0,75) | 0,5 | 4,013 | 3,58 | 3,688 | 11,32 | 3,75 |
| M5 | 1 | 0,8 | 0,5 | 4,48 | 4,019 | 4,134 | 14,18 | 4,2 |
| M6 | 1 | 1,0 | 0,75; 0,5 | 5,35 | 4,773 | 4,917 | 20,12 | 5,0 |
| M7 | 2 | 1,0 | 0,75; 0,5 | 6,35 | 5,773 | 5,917 | 28,86 | 6,0 |
| M8 | 1 | 1,25 | 1; 0,75; 0,5 | 7,188 | 6,466 | 6,647 | 36,61 | 6,75 |
| M10 | 1 | 1,5 | 1,25; 1; 0,75; 0,5 | 9,026 | 8,16 | 8,376 | 57,99 | 8,5 |
| M12 | 1 | 1,75 | 1,5; 1,25; 1; 0,75; 0,5 | 10,863 | 9,853 | 10,106 | 84,27 | 10,25 |
| M14 | 2 | 2,0 | 1,5; 1,25; 1; 0,75; 0,5 | 12,701 | 11,546 | 11,835 | 115,44 | 12,0 |
| M16 | 1 | 2,0 | 1,5; 1; 0,75; 0,5 | 14,701 | 13,546 | 13,835 | 156,67 | 14,0 |
| M18 | 2 | 2,5 | 2; 1,5; 1; 0,75; 0,5 | 16,376 | 14,933 | 15,294 | 192,47 | 15,5 |
| M20 | 1 | 2,5 | 2; 1,5; 1; 0,75; 0,5 | 18,376 | 16,933 | 17,294 | 244,79 | 17,5 |
| M22 | 2 | 2,5 | 2; 1,5; 1; 0,75; 0,5 | 20,376 | 18,933 | 19,294 | 303,4 | 19,5 |
| M24 | 1 | 3,0 | 2; 1,5; 1; 0,75 | 22,051 | 20,319 | 20,752 | 352,5 | 21,0 |
| M27 | 2 | 3,0 | 2; 1,5; 1; 0,75 | 25,051 | 23,319 | 23,752 | 459,41 | 24,0 |
| M30 | 1 | 3,5 | (3); 2; 1,5; 1; 0,75 | 27,727 | 25,706 | 26,211 | 560,59 | 26,5 |
| M33 | 2 | 3,5 | (3); 2; 1,5; 1; 0,75 | 30,727 | 28,706 | 29,211 | 693,55 | 29,5 |
| M36 | 1 | 4,0 | 3; 2; 1,5; 1 | 33,402 | 31,093 | 31,67 | 816,72 | 32,0 |
| M39 | 2 | 4,0 | 3; 2; 1,5; 1 | 36,402 | 34,093 | 34,67 | 975,75 | 35,0 |
| M42 | 1 | 4,5 | (4); 3; 2; 1,5; 1 | 39,077 | 36,479 | 37,129 | 1120,91 | 37,5 |
| M45 | 2 | 4,5 | (4); 3; 2; 1,5; 1 | 42,077 | 39,479 | 40,129 | 1306,0 | 40,5 |
| M48 | 1 | 5,0 | (4); 3; 2; 1,5; 1 | 44,752 | 41,866 | 42,587 | 1473,15 | 43,0 |
| M52 | 2 | 5,0 | (4); 3; 2; 1,5; 1 | 48,752 | 45,866 | 46,587 | 1757,83 | 47,0 |
| M56 | 1 | 5,5 | 4; 3; 2; 1,5; 1 | 52,428 | 49,252 | 50,046 | 2030,02 | 50,5 |
| M60 | 2 | (5,5) | 4; 3; 2; 1,5; 1 | 56,428 | 53,252 | 54,046 | 2362,02 | 54,5 |
| M64 | 1 | 6,0 | 4; 3; 2; 1,5; 1 | 60,103 | 56,639 | 57,505 | 2675,97 | 58,0 |
| M68 | 2 | 6,0 | 4; 3; 2; 1,5; 1 | 64,103 | 60,639 | 61,505 | 3055,29 | 62,0 |

Bước nhỏ ưu tiên dùng trong Shigley T8-1: M8×1; M10×1,25; M12×1,25; M14×1,5; M16×1,5; M20×1,5; M24×2; M30×2; M36×2 … M64×2 (đều có trong cột bước nhỏ ở trên).

## 4. Đường kính mũi khoan lỗ ren (tarô) **[KN]**
- Thông lệ (ISO 2306): **mũi khoan ≈ d − P** (bước lớn). Phải nằm trong khoảng **D1 ≤ d_khoan ≤ D1 max** (D1 max = D1 + TD1 theo miền dung sai 6H, xem A09; tính bằng `thread_tol.py`).
- Các giá trị d − P có 2 chữ số thập phân thì dùng mũi khoan thông dụng gần nhất: **M8 → 6,8**; **M12 → 10,2**; **M2,5 → 2,05**; **M1,6 → 1,25**; **M4,5 → 3,7 hoặc 3,8**.
- Ren bước nhỏ: d − P bước nhỏ (ví dụ M12×1,5 → 10,5; M16×1,5 → 14,5).
- Vật liệu dẻo (nhôm, đồng) hoặc tarô cán (không phoi) dùng đường kính khoan lớn hơn – theo catalog dụng cụ.

## 5. Chiều dài ren và lỗ ren (nhắc lại từ C05)
- Lỗ ren không ghi chiều sâu khoan → **chiều sâu khoan = 1,25 × chiều dài ren** (VK1).
- Chiều dài vặn ren (vít cấy, vít) l1: **thép, đồng ≈ d**; **gang ≈ 1,25d**; **nhôm ≈ 2d** (VK1 tr.95, 97).
- Đáy lỗ khoan côn 120° (vẽ), mép vát miệng lỗ ren **[KN]**: vát 90°–120° đến đường kính ≈ d.

## 6. Áp dụng trong phần mềm
- Inventor *Hole → Tapped* và SolidWorks *Hole Wizard → Straight Tap*: chọn **ISO Metric profile**, đúng **dãy bước**. Phần mềm tự lấy d khoan, kiểm lại với §4.
- Ghi chú lỗ ren: `M12 - 6H ↧ 20` / khoan `Ø10,2 ↧ 25` (C04, C05). Tránh để phần mềm sinh `M12x1.75` (bước lớn không được ghi): sửa *Hole Note* style bỏ `x<Pitch>` khi là bước lớn.
- Khi cần trị số chính xác: đọc `data/metric_thread.csv` (cột: d, day, buoc_tho, buoc_nho, tranh_dung, d2, d3, D1, As_mm2, At_shigley, khoan_lo_ren_KN = d − P).
