---
id: D06
title: Ổ bi đỡ một dãy (loạt 68, 69, 160, 60, 62, 63) – kích thước d × D × B, mép vát, kích thước vai lắp, tải trọng động C; cách đọc ký hiệu ổ
nhom: D – Tra cứu kích thước tiêu chuẩn
tieu_chuan: ISO 15 (kích thước bao ổ đỡ), ISO 355, TCVN 1481-85 [KN]; ký hiệu ISO / NSK / SKF
nguon:
  - "NSK catalog trang B8–B9 (ổ bi đỡ d10–22) – file 'Bearing SKF Standard d10-22.pdf' (thực tế là trang catalog NSK)"
  - "Misumi Technical Data tr.624 'Bearing Mounting Dimensions'"
  - "Shigley Table 11-2 (ổ bi đỡ loạt 02, d10–95: D, B, r, dS, dH, C10, C0), Table 11-3 (loạt kích thước 02 và 03 đến d150)"
  - "VK2 mục 9.8.3 (ký hiệu ổ theo hệ cũ)"
  - "Dữ liệu máy đọc: data/bearing_deep_groove.csv"
phien_ban: 2026-12 (Đợt 2)
trang_thai: verified (d, D, B khớp nhau giữa các nguồn ở mọi hàng trùng)
tu_khoa: [ổ lăn, ổ bi đỡ, vòng bi, 6205, 6305, 6000, loạt 62, loạt 63, kích thước ổ, vai trục, góc lượn, tải trọng động C, ký hiệu ổ lăn]
---

# D06 – Ổ bi đỡ một dãy

## 1. Đọc ký hiệu ổ
**Hệ ISO / catalog quốc tế** (SKF, NSK, NTN, Misumi) **[KN – cấu trúc ký hiệu]**:
- Chữ số đầu: loại ổ (**6** bi đỡ, 7 bi đỡ chặn, 3 côn, N/NU đũa trụ, 1/2 tự lựa, 5 chặn…).
- Chữ số tiếp: **loạt kích thước** (8, 9 siêu mỏng; 0 đặc biệt nhẹ; **2 nhẹ**; **3 trung**; 4 nặng). Loạt 160xx là ổ mỏng của loạt 0.
- Hai số cuối: **mã lỗ**: 00 = 10, 01 = 12, 02 = 15, 03 = 17; **04 trở lên: d = mã × 5** (6205 → d 25). Ổ lỗ đặc biệt ghi "/d": 62/22 → d = 22.
- Hậu tố **[KN]**: ZZ / 2Z (2 nắp che thép), 2RS / DDU / VV (2 phớt cao su), N / NR (rãnh / vòng chặn ngoài), C3 (khe hở lớn hơn thường), P6, P5 (cấp chính xác, A06 §1).

**Hệ cũ TCVN / GOST** (VK2 tr.76; A06 §1): đọc **từ phải sang trái**: 2 số đầu = mã lỗ (như trên); số thứ 3 = cỡ ổ (theo D); số thứ 4 = loại ổ (0 bi đỡ, 7 côn…); số 5–6 cấu tạo; số 7 cỡ chiều rộng. Ví dụ `7209`: ổ đũa côn, cỡ nhẹ, d = 45. `205` (hệ cũ) ↔ `6205` (ISO).

## 2. Kích thước (mm) – tải trọng C (kN)
- **rs min**: mép vát nhỏ nhất của vòng ổ. **ds min / DH max**: đường kính vai trục nhỏ nhất / vai lỗ thân lớn nhất (Misumi). **dS / dH**: đường kính vai (Shigley). **r lượn**: bán kính góc lượn lớn nhất ở chân vai (Shigley; Misumi R max xem A06 §7).
- C: tải trọng động cơ sở (Shigley C10 cho loạt 62; NSK Cr cho các loạt khác). Chỉ để chọn sơ bộ – tính tuổi thọ theo Shigley Ch.11 hoặc catalog.
- Hai nguồn vai trục khác nhau nhẹ (ví dụ 6204: Misumi ds min 26, Shigley dS 25) → dùng **giá trị lớn hơn cho vai trục** và **nhỏ hơn cho vai lỗ** để an toàn **[KN]**.

### Loạt 68 (siêu mỏng) – NSK

| Ký hiệu | d | D | B | rs min | ds min / DH max (Misumi) | dS / dH, r lượn (Shigley) | C (kN) | Nguồn |
|---|---|---|---|---|---|---|---|---|
| 6800 | 10 | 19 | 5 | 0,3 | – | – | 1,72 | NSK B8 |
| 6801 | 12 | 21 | 5 | 0,3 | – | – | 1,92 | NSK B8 |
| 6802 | 15 | 24 | 5 | 0,3 | – | – | 2,07 | NSK B8 |
| 6803 | 17 | 26 | 5 | 0,3 | – | – | 2,63 | NSK B8 |
| 6804 | 20 | 32 | 7 | 0,3 | – | – | 4,0 | NSK B8 |

### Loạt 69 – NSK

| Ký hiệu | d | D | B | rs min | ds min / DH max (Misumi) | dS / dH, r lượn (Shigley) | C (kN) | Nguồn |
|---|---|---|---|---|---|---|---|---|
| 6900 | 10 | 22 | 6 | 0,3 | – | – | 2,7 | NSK B8 |
| 6901 | 12 | 24 | 6 | 0,3 | – | – | 2,89 | NSK B8 |
| 6902 | 15 | 28 | 7 | 0,3 | – | – | 4,35 | NSK B8 |
| 6903 | 17 | 30 | 7 | 0,3 | – | – | 4,6 | NSK B8 |
| 6904 | 20 | 37 | 9 | 0,3 | – | – | 6,4 | NSK B8 |

### Loạt 160 – NSK

| Ký hiệu | d | D | B | rs min | ds min / DH max (Misumi) | dS / dH, r lượn (Shigley) | C (kN) | Nguồn |
|---|---|---|---|---|---|---|---|---|
| 16001 | 12 | 28 | 7 | 0,3 | – | – | 5,1 | NSK B8 |
| 16002 | 15 | 32 | 8 | 0,3 | – | – | 5,6 | NSK B8 |
| 16003 | 17 | 35 | 8 | 0,3 | – | – | 6,0 | NSK B8 |
| 16004 | 20 | 42 | 8 | 0,3 | – | – | 7,9 | NSK B8 |

### Loạt 60 (cỡ đặc biệt nhẹ)

| Ký hiệu | d | D | B | rs min | ds min / DH max (Misumi) | dS / dH, r lượn (Shigley) | C (kN) | Nguồn |
|---|---|---|---|---|---|---|---|---|
| 6000 | 10 | 26 | 8 | 0,3 | 12,5 / 23,5 | – | 4,55 | NSK B8; Misumi tr.624 |
| 6001 | 12 | 28 | 8 | 0,3 | 14,5 / 25,5 | – | 5,1 | NSK B8; Misumi tr.624 |
| 6002 | 15 | 32 | 9 | 0,3 | 17,5 / 29,5 | – | 5,6 | NSK B8; Misumi tr.624 |
| 6003 | 17 | 35 | 10 | 0,3 | 19,5 / 32,5 | – | 6,0 | NSK B8; Misumi tr.624 |
| 6004 | 20 | 42 | 12 | 0,6 | 25 / 37 | – | 9,4 | NSK B8; Misumi tr.624 |
| 60/22 | 22 | 44 | 12 | 0,6 | – | – | 9,4 | NSK B8 |
| 6005 | 25 | 47 | 12 | 0,6 | 30 / 42 | – | – | Misumi tr.624 |
| 6006 | 30 | 55 | 13 | 1 | 36 / 49 | – | – | Misumi tr.624 |
| 6007 | 35 | 62 | 14 | 1 | 41 / 56 | – | – | Misumi tr.624 |
| 6008 | 40 | 68 | 15 | 1 | 46 / 62 | – | – | Misumi tr.624 |
| 6010 | 50 | 80 | 16 | 1 | 56 / 74 | – | – | Misumi tr.624 |
| 6011 | 55 | 90 | 18 | 1,1 | 62 / 83 | – | – | Misumi tr.624 |
| 6012 | 60 | 95 | 18 | 1,1 | 67 / 88 | – | – | Misumi tr.624 |
| 6013 | 65 | 100 | 18 | 1,1 | 72 / 93 | – | – | Misumi tr.624 |
| 6014 | 70 | 110 | 20 | 1,1 | 77 / 103 | – | – | Misumi tr.624 |
| 6015 | 75 | 115 | 20 | 1,1 | 82 / 108 | – | – | Misumi tr.624 |

### Loạt 62 (cỡ nhẹ)

| Ký hiệu | d | D | B | rs min | ds min / DH max (Misumi) | dS / dH, r lượn (Shigley) | C (kN) | Nguồn |
|---|---|---|---|---|---|---|---|---|
| 6200 | 10 | 30 | 9 | 0,6 | – | 12,5 / 27, 0,6 | 5,07 | NSK B8; Shigley T11-2 |
| 6201 | 12 | 32 | 10 | 0,6 | 17 / 27 | 14,5 / 28, 0,6 | 6,89 | NSK B8; Misumi tr.624; Shigley T11-2 |
| 6202 | 15 | 35 | 11 | 0,6 | 20 / 30 | 17,5 / 31, 0,6 | 7,8 | NSK B8; Misumi tr.624; Shigley T11-2 |
| 6203 | 17 | 40 | 12 | 0,6 | 22 / 35 | 19,5 / 34, 0,6 | 9,56 | NSK B8; Misumi tr.624; Shigley T11-2 |
| 6204 | 20 | 47 | 14 | 1 | 26 / 41 | 25 / 41, 1,0 | 12,7 | NSK B8; Misumi tr.624; Shigley T11-2 |
| 62/22 | 22 | 50 | 14 | 1 | – | – | 12,9 | NSK B8 |
| 6205 | 25 | 52 | 15 | 1 | 31 / 46 | 30 / 47, 1,0 | 14,0 | Misumi tr.624; Shigley T11-2 |
| 6206 | 30 | 62 | 16 | 1 | 36 / 56 | 35 / 55, 1,0 | 19,5 | Misumi tr.624; Shigley T11-2 |
| 6207 | 35 | 72 | 17 | – | – | 41 / 65, 1,0 | 25,5 | Shigley T11-2 |
| 6208 | 40 | 80 | 18 | 1,1 | 47 / 73 | 46 / 72, 1,0 | 30,7 | Misumi tr.624; Shigley T11-2 |
| 6209 | 45 | 85 | 19 | – | – | 52 / 77, 1,0 | 33,2 | Shigley T11-2 |
| 6210 | 50 | 90 | 20 | 1,1 | 57 / 83 | 56 / 82, 1,0 | 35,1 | Misumi tr.624; Shigley T11-2 |
| 6211 | 55 | 100 | 21 | 1,5 | 63,5 / 91,5 | 63 / 90, 1,5 | 43,6 | Misumi tr.624; Shigley T11-2 |
| 6212 | 60 | 110 | 22 | 1,5 | 68,5 / 101,5 | 70 / 99, 1,5 | 47,5 | Misumi tr.624; Shigley T11-2 |
| 6213 | 65 | 120 | 23 | – | – | 74 / 109, 1,5 | 55,9 | Shigley T11-2 |
| 6214 | 70 | 125 | 24 | 1,5 | 78,5 / 116,5 | 79 / 114, 1,5 | 61,8 | Misumi tr.624; Shigley T11-2 |
| 6215 | 75 | 130 | 25 | – | – | 86 / 119, 1,5 | 66,3 | Shigley T11-2 |
| 6216 | 80 | 140 | 26 | – | – | 93 / 127, 2,0 | 70,2 | Shigley T11-2 |
| 6217 | 85 | 150 | 28 | – | – | 99 / 136, 2,0 | 83,2 | Shigley T11-2 |
| 6218 | 90 | 160 | 30 | – | – | 104 / 146, 2,0 | 95,6 | Shigley T11-2 |
| 6219 | 95 | 170 | 32 | – | – | 110 / 156, 2,0 | 108 | Shigley T11-2 |
| 6220 | 100 | 180 | 34 | – | – | – | – | Shigley T11-3 (loạt kích thước 02) |
| 6222 | 110 | 200 | 38 | – | – | – | – | Shigley T11-3 (loạt kích thước 02) |
| 6224 | 120 | 215 | 40 | – | – | – | – | Shigley T11-3 (loạt kích thước 02) |
| 6226 | 130 | 230 | 40 | – | – | – | – | Shigley T11-3 (loạt kích thước 02) |
| 6228 | 140 | 250 | 42 | – | – | – | – | Shigley T11-3 (loạt kích thước 02) |
| 6230 | 150 | 270 | 45 | – | – | – | – | Shigley T11-3 (loạt kích thước 02) |

### Loạt 63 (cỡ trung)

| Ký hiệu | d | D | B | rs min | ds min / DH max (Misumi) | dS / dH, r lượn (Shigley) | C (kN) | Nguồn |
|---|---|---|---|---|---|---|---|---|
| 6300 | 10 | 35 | 11 | 0,6 | – | – | 8,1 | NSK B8 |
| 6301 | 12 | 37 | 12 | 1 | – | – | 9,7 | NSK B8 |
| 6302 | 15 | 42 | 13 | 1 | 21 / 36 | – | 11,4 | NSK B8; Misumi tr.624 |
| 6303 | 17 | 47 | 14 | 1 | 23 / 41 | – | 13,6 | NSK B8; Misumi tr.624 |
| 6304 | 20 | 52 | 15 | 1,1 | 27 / 45 | – | 15,9 | NSK B8; Misumi tr.624 |
| 63/22 | 22 | 56 | 16 | 1,1 | – | – | 18,4 | NSK B8 |
| 6305 | 25 | 62 | 17 | 1,1 | 32 / 55 | – | – | Misumi tr.624; Shigley T11-3 (loạt kích thước 03) |
| 6306 | 30 | 72 | 19 | 1,1 | 37 / 65 | – | – | Misumi tr.624; Shigley T11-3 (loạt kích thước 03) |
| 6307 | 35 | 80 | 21 | 1,5 | 43,5 / 71,5 | – | – | Misumi tr.624; Shigley T11-3 (loạt kích thước 03) |
| 6308 | 40 | 90 | 23 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6309 | 45 | 100 | 25 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6310 | 50 | 110 | 27 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6311 | 55 | 120 | 29 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6312 | 60 | 130 | 31 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6313 | 65 | 140 | 33 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6314 | 70 | 150 | 35 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6315 | 75 | 160 | 37 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6316 | 80 | 170 | 39 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6317 | 85 | 180 | 41 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6318 | 90 | 190 | 43 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6319 | 95 | 200 | 45 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6320 | 100 | 215 | 47 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6322 | 110 | 240 | 50 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6324 | 120 | 260 | 55 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6326 | 130 | 280 | 58 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6328 | 140 | 300 | 62 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |
| 6330 | 150 | 320 | 65 | – | – | – | – | Shigley T11-3 (loạt kích thước 03) |

Loạt 63 với d ≥ 25 và loạt 62 với d ≥ 100 lấy từ Shigley T11-3 (loạt **kích thước** 02/03 của ổ đũa trụ – cùng kích thước bao ISO 15 với ổ bi 62/63 **[KN]**): chỉ có d, D, B. Mép vát và vai lắp phải tra catalog.

## 3. Thiết kế chỗ lắp ổ
- Lắp ghép trục/lỗ, dung sai hình dạng, độ đảo vai, nhám: **A06**.
- **Bán kính góc lượn chân vai ≤ rs min của ổ** (hoặc R max của Misumi). Nếu cần góc lượn lớn hơn để giảm tập trung ứng suất, dùng **rãnh thoát dao** hoặc **vòng đệm vai** (C09 §7).
- Chiều cao vai: ds ≥ ds min (để vòng trong tựa đủ), nhưng phải **thấp hơn đường kính ngoài vòng trong** để có chỗ đặt dụng cụ tháo ổ **[KN]**. ⚠️ Bảng này **không có** đường kính vai tối đa (da max) và đường kính ngoài vòng trong → tra catalog hãng khi chọn vai trục (phát hiện khi test 01/12/2026).
- Cố định dọc trục: vai + vòng chặn (D05), đai ốc hãm + vòng đệm hãm, nắp ổ.

## 4. Áp dụng trong phần mềm
- Inventor *Content Center → Shaft Parts → Bearings → Ball Bearings → Deep Groove* (ISO 15 / SKF / NSK). SolidWorks *Toolbox → Bearings → Ball Bearings → Radial Ball Bearing (ISO)*.
- Khi chèn ổ, kiểm d, D, B với bảng. Đặt **BOM Structure = Purchased**. Bảng kê ghi ký hiệu đầy đủ kể cả hậu tố (`Ổ lăn 6205-2Z/C3`).
- Biểu diễn trên bản vẽ lắp theo C07 §5 (ISO 8826).
