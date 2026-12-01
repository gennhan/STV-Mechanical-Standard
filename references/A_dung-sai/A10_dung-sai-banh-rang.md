---
id: A10
title: Dung sai truyền động bánh răng trụ – cấp chính xác 1…12, ba mức (động học, làm việc êm, tiếp xúc), dạng đối tiếp và khe hở cạnh răng, trị số Fr, fpt, ff, Fβ, jn min, fa, yêu cầu phôi, lắp bánh răng trên trục, khoảng pháp tuyến chung W
nhom: A – Dung sai lắp ghép
tieu_chuan: TCVN 1067-84 (≈ GOST 1643-81; khác hệ ISO 1328) – truyền động bánh răng trụ thân khai m 1…55 mm, d đến 6300 mm, b đến 1250 mm
nguon:
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn, Ch.7: mục 7.2 (tr.247–252), Bảng 7.7 (tr.255–256), 7.9 (tr.258–259), 7.12 (tr.264–265), 7.13 (tr.266), 7.14 (tr.268–269), 7.15 (tr.270), 7.16 (tr.271), 7.26 (tr.282), 7.27 (tr.283), 7.28 (tr.283–285), 7.29 (tr.285–289) – đọc ảnh 150 dpi"
  - "Dữ liệu máy đọc: data/gear_tol.csv; script scripts/gear_w.py (W kiểm khớp Bảng 7.29)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified ⚠️ 1 ô ngoài dãy số ưu tiên, 4 hàng Fr cấp 9 cần đối chiếu (mục 4)
du_lieu_may: [data/gear_tol.csv]
tu_khoa: [dung sai bánh răng, cấp chính xác bánh răng, TCVN 1067, GOST 1643, 8-7-7-B, dạng đối tiếp, khe hở cạnh răng, jn min, fa, độ đảo hướng kính Fr, sai lệch bước fpt, sai số prôfin ff, hướng răng Fβ, vết tiếp xúc, khoảng pháp tuyến chung W, phôi bánh răng, độ đảo mặt mút, lắp bánh răng trên trục]
---

# A10 – Dung sai bánh răng trụ (TCVN 1067-84)

> Bộ chuẩn bánh răng của TCVN theo hệ **GOST** (12 cấp, ba mức, dạng đối tiếp A…H). Thông số trên bản vẽ (bảng thông số, C07 §2.2) ghi theo hệ này. Nếu khách hàng yêu cầu ISO 1328 / AGMA, **không quy đổi tương đương từ bảng này** – hỏi lại người dùng.

## 1. Cấp chính xác, ba mức và dạng đối tiếp [NĐT tr.247–252]
- **12 cấp** (1 chính xác nhất). Bánh răng trụ m > 1 mm chưa quy định cấp 1, 2.
- Ba **mức chính xác** có thể chọn cấp khác nhau: **động học** (sai số góc quay sau một vòng – quan trọng cho truyền động chia độ), **làm việc êm** (sai số chu kỳ – quan trọng cho tốc độ cao), **tiếp xúc răng** (vết tiếp xúc – quan trọng cho tải lớn, tốc độ chậm).
- Quy tắc phối hợp: mức **làm việc êm** không cao hơn quá **2 cấp** và không thấp hơn quá **1 cấp** so với mức động học; mức **tiếp xúc** cao hơn hoặc thấp hơn tối đa **1 cấp** so với mức làm việc êm.
- **Dạng đối tiếp** (theo khe hở cạnh răng cần thiết jn min, tăng dần): **H** (jn min = 0), **E**, **D**, **C**, **B** (bình thường), **A** (lớn). **Loại dung sai khe hở** Tjn: x, y, z, a, b, c, d, h (giảm dần). Tương ứng mặc định: H, E → h; D → d; C → c; B → b; A → a. **Cấp sai lệch khoảng cách trục** I…VI (Bảng 4.5).
- **Ký hiệu trên bản vẽ**:
  - `7-B TCVN 1067-84`: cả ba mức cấp 7, dạng đối tiếp B, loại dung sai b (không ghi).
  - `8-7-6-Ba TCVN 1067-84`: động học cấp 8, êm cấp 7, tiếp xúc cấp 6; đối tiếp B, dung sai a (không tương ứng).
  - `7-Ca/V-128 TCVN 1067-84`: cấp 7, đối tiếp C, dung sai a, cấp sai lệch khoảng cách trục V (không tương ứng), jn min tính toán 128 µm (NĐT tr.270).

## 2. Chọn cấp chính xác
### 2.1 Theo điều kiện làm việc và tốc độ vòng (NĐT Bảng 7.14, m > 1 mm)
| Cấp | Điều kiện sử dụng | v (m/s) răng thẳng | v răng nghiêng | Hiệu suất ≥ | Gia công lần cuối mặt răng |
|---|---|---|---|---|---|
| 3 | Truyền động đặc biệt chính xác, tua bin tốc độ đặc biệt cao; bánh răng đo cho cấp 5–6 | > 40 | > 75 | 0,99 | Mài đặc biệt thận trọng và nghiền |
| 4 | Phân độ rất chính xác, tua bin tốc độ cao; bánh răng đo cho cấp 7 | > 35 | > 70 | 0,99 | Mài thận trọng, nghiền |
| 5 | Phân độ chính xác, tốc độ cao ổn định không ồn; bánh răng đo cho cấp 8, 9 | > 20 | > 40 | 0,99 | Mài thận trọng, nghiền hoặc cà |
| 6 | Tốc độ cao, ổn định, không ồn, hiệu suất cao nhất; máy bay, ô tô; cơ cấu tính | ≤ 15 | ≤ 30 | 0,99 | Mài thận trọng hoặc cà |
| **7** | Tốc độ hơi cao, công suất vừa; xích chạy dao máy công cụ, **hộp giảm tốc tốc độ**, ô tô, máy bay | ≤ 10 | ≤ 15 | 0,98 | Gia công bằng dụng cụ chính xác; bánh răng tôi phải gia công tinh (mài, cà, nghiền) |
| **8** | **Chế tạo máy nói chung**, máy công cụ không thuộc xích phân độ, ô tô, máy bay không quan trọng, cơ cấu nâng, máy nông nghiệp, **hộp giảm tốc thường** | ≤ 6 | ≤ 10 | 0,97 | Không mài; khi cần thì gia công tinh hoặc nghiền |
| 9 | Công việc thô, không yêu cầu độ chính xác; truyền động không tải | ≤ 2 | ≤ 4 | 0,96 | Không yêu cầu |

**Nhám mặt làm việc của răng** (chú thích Bảng 7.14): cấp 3–5: Ra ≤ 0,63; cấp 6: Ra ≤ 0,63; cấp 7: Ra ≤ 1,25; cấp 8: Rz ≤ 20; cấp 9: Rz ≤ 40 µm.

### 2.2 Theo loại sản phẩm (NĐT Bảng 7.15)
| Sản phẩm | Cấp | Sản phẩm | Cấp |
|---|---|---|---|
| Bánh răng đo | 3–5 | Máy kéo | 6–8 |
| Hộp giảm tốc tua bin | 3–6 | **Hộp giảm tốc công dụng chung** | **6–8** |
| Máy cắt kim loại | 3–7 | Máy cán | 6–9 |
| Đường sắt | 5–7 | Tời mỏ | 8–10 |
| Ô tô con | 5–8 | Cơ cấu nâng | 7–12 |
| Ô tô tải | 7–9 | Máy nông nghiệp | 8–12 |

**Mặc định cho skill [KN]**: hộp giảm tốc thông dụng **`8-B TCVN 1067-84`** (v ≤ 6 m/s răng thẳng) hoặc **`7-C`** khi tốc độ cao hơn.

## 3. Vết tiếp xúc tổng tối thiểu (NĐT Bảng 7.13) – %
| Cấp | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| Theo chiều cao răng ≥ | 65 | 60 | 55 | 50 | 45 | 40 | 30 | 25 | 20 |
| Theo chiều dài răng ≥ | 95 | 90 | 80 | 70 | 60 | 50 | 40 | 30 | 25 |

## 4. Trị số dung sai (cấp 6…9)
### 4.1 Dung sai độ đảo hướng kính vành răng Fr (µm) – mức chính xác động học (NĐT Bảng 7.7)

| Cấp | m (mm) | d ≤ 125 | 125–400 | 400–800 | 800–1600 | 1600–2500 | 2500–4000 | 4000–6300 |
|---|---|---|---|---|---|---|---|---|
| 6 | 1-3,5 | 25 | 36 | 45 | 50 | 56 | – | – |
| 6 | 3,5-6,3 | 28 | 40 | 50 | 56 | 63 | 71 | – |
| 6 | 6,3-10 | 32 | 45 | 56 | 63 | 71 | 80 | 90 |
| 6 | 10-16 | – | 50 | 63 | 71 | 80 | 90 | 100 |
| 7 | 1-3,5 | 36 | 50 | 63 | 71 | 80 | – | – |
| 7 | 3,5-6,3 | 40 | 56 | 71 | 80 | 90 | 110 | – |
| 7 | 6,3-10 | 45 | 63 | 80 | 90 | 100 | 112 | 125 |
| 7 | 10-16 | – | 71 | 90 | 100 | 112 | 125 | 140 |
| 7 | 16-25 | – | 80 | 100 | 112 | 125 | 140 | 160 |
| 8 | 1-3,5 | 45 | 63 | 80 | 90 | 100 | – | – |
| 8 | 3,5-6,3 | 50 | 71 | 90 | 100 | 112 | 125 | – |
| 8 | 6,3-10 | 56 | 80 | 100 | 112 | 125 | 140 | 160 |
| 8 | 10-16 | – | 90 | 112 | 125 | 140 | 160 | 180 |
| 8 | 16-25 | – | 100 | 125 | 140 | 160 | 180 | 200 |
| 8 | 25-40 | – | – | 140 | 160 | 190 | 224 | 250 |
| 9 | 1-3,5 | 71 | 80 | 100 | 112 | 125 | – | – |
| 9 | 3,5-6,3 | 80 | 100 | 112 | 125 | 140 | 160 | – |
| 9 | 6,3-10 | 90 | 112 | 125 | 140 | 160 | 180 | 200 |
| 9 | 10-16 | – | 125 | 160 | 160 | 180 | 200 | 224 |
| 9 | 16-25 | – | 160 | 200 | 200 | 224 | 224 | 250 |
| 9 | 25-40 | – | – | 250 | 250 | 280 | 280 | 315 |
| 9 | 40-55 | – | – | 315 | 315 | 355 | 355 | 400 |

### 4.2 Sai lệch giới hạn bước răng ±fpt (µm) – mức làm việc êm (NĐT Bảng 7.9)

| Cấp | m (mm) | d ≤ 125 | 125–400 | 400–800 | 800–1600 | 1600–2500 | 2500–4000 | 4000–6300 |
|---|---|---|---|---|---|---|---|---|
| 6 | 1-3,5 | ±10 | ±11 | ±13 | ±14 | ±16 | – | – |
| 6 | 3,5-6,3 | ±13 | ±14 | ±14 | ±16 | ±18 | ±20 | – |
| 6 | 6,3-10 | ±14 | ±16 | ±18 | ±18 | ±20 | ±22 | ±25 |
| 6 | 10-16 | – | ±18 | ±20 | ±20 | ±22 | ±25 | ±28 |
| 7 | 1-3,5 | ±14 | ±16 | ±18 | ±20 | ±22 | – | – |
| 7 | 3,5-6,3 | ±18 | ±20 | ±20 | ±22 | ±25 | ±28 | – |
| 7 | 6,3-10 | ±20 | ±22 | ±25 | ±25 | ±28 | ±32 | ±36 |
| 7 | 10-16 | – | ±25 | ±28 | ±28 | ±32 | ±36 | ±40 |
| 7 | 16-25 | – | ±32 | ±36 | ±36 | ±40 | ±40 | ±45 |
| 8 | 1-3,5 | ±20 | ±22 | ±25 | ±28 | ±32 | – | – |
| 8 | 3,5-6,3 | ±25 | ±28 | ±28 | ±32 | ±36 | ±40 | – |
| 8 | 6,3-10 | ±28 | ±32 | ±36 | ±36 | ±40 | ±45 | ±50 |
| 8 | 10-16 | – | ±36 | ±40 | ±40 | ±45 | ±50 | ±50 |
| 8 | 16-25 | – | ±45 | ±50 | ±50 | ±56 | ±56 | ±63 |
| 8 | 25-40 | – | – | ±63 | ±63 | ±71 | ±71 | ±80 |

### 4.3 Dung sai sai số prôfin răng ff (µm) – mức làm việc êm (NĐT Bảng 7.9)

| Cấp | m (mm) | d ≤ 125 | 125–400 | 400–800 | 800–1600 | 1600–2500 | 2500–4000 | 4000–6300 |
|---|---|---|---|---|---|---|---|---|
| 6 | 1-3,5 | 8 | 9 | 12 | 17 | 24 | – | – |
| 6 | 3,5-6,3 | 10 | 11 | 16 | 18 | 25 | 34 | – |
| 6 | 6,3-10 | 12 | 13 | 16 | 20 | 28 | 36 | 53 |
| 6 | 10-16 | – | 16 | 18 | 22 | 30 | 38 | 56 |
| 7 | 1-3,5 | 11 | 13 | 17 | 24 | 36 | – | – |
| 7 | 3,5-6,3 | 14 | 16 | 20 | 28 | 38 | 53 | – |
| 7 | 6,3-10 | 17 | 19 | 24 | 30 | 40 | 56 | 80 |
| 7 | 10-16 | – | 22 | 26 | 34 | 45 | 60 | 85 |
| 7 | 16-25 | – | 30 | 36 | 42 | 53 | 67 | 95 |

### 4.4 Dung sai hướng răng Fβ (µm) – mức tiếp xúc (NĐT Bảng 7.12), theo chiều rộng vành răng b (mm)

| Cấp | b ≤ 40 | 40–100 | 100–160 | 160–250 | 250–400 | 400–630 | 630–1000 | 1000–1250 |
|---|---|---|---|---|---|---|---|---|
| 6 | 9 | 12 | 16 | 20 | 25 | 28 | 32 | 40 |
| 7 | 11 | 16 | 20 | 25 | 28 | 32 | 40 | 50 |
| 8 | 18 | 25 | 32 | 40 | 45 | 56 | – | – |
| 9 | 28 | 40 | 50 | 63 | 71 | 90 | – | – |

Bánh răng chữ V: b là ½ chiều rộng vành răng.

### 4.5 Khe hở cạnh răng cần thiết jn min và sai lệch khoảng cách trục ±fa (µm) – NĐT Bảng 7.16

| Dạng đối tiếp | Cấp fa | aw ≤ 80 | 80–125 | 125–180 | 180–250 | 250–315 | 315–400 | 400–500 | 500–630 | 630–800 | 800–1000 | 1000–1250 | 1250–1600 | 1600–2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H – jn min | II | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E – jn min | II | 30 | 35 | 40 | 46 | 52 | 57 | 63 | 70 | 80 | 90 | 105 | 125 | 150 |
| D – jn min | III | 46 | 54 | 63 | 72 | 81 | 89 | 97 | 110 | 125 | 140 | 165 | 195 | 230 |
| C – jn min | IV | 71 | 87 | 100 | 115 | 130 | 140 | 155 | 175 | 200 | 230 | 260 | 310 | 370 |
| B – jn min | V | 120 | 140 | 160 | 185 | 210 | 230 | 250 | 280 | 320 | 360 | 420 | 500 | 600 |
| A – jn min | VI | 190 | 220 | 250 | 290 | 320 | 360 | 400 | 440 | 500 | 560 | 660 | 780 | 920 |
| – – ±fa | I | ±10 | ±11 | ±12 | ±14 | ±16 | ±18 | ±20 | ±22 | ±25 | ±28 | ±35 | ±40 | ±45 |
| H, E – ±fa | II | ±16 | ±18 | ±20 | ±22 | ±25 | ±28 | ±30 | ±35 | ±40 | ±45 | ±50 | ±60 | ±70 |
| D – ±fa | III | ±25 | ±28 | ±30 | ±35 | ±40 | ±45 | ±50 | ±55 | ±60 | ±70 | ±80 | ±100 | ±110 |
| C – ±fa | IV | ±35 | ±45 | ±50 | ±55 | ±60 | ±70 | ±80 | ±90 | ±100 | ±110 | ±140 | ±160 | ±180 |
| B – ±fa | V | ±60 | ±70 | ±80 | ±90 | ±100 | ±110 | ±120 | ±140 | ±160 | ±180 | ±220 | ±250 | ±300 |
| A – ±fa | VI | ±100 | ±110 | ±120 | ±140 | ±160 | ±180 | ±200 | ±220 | ±250 | ±280 | ±350 | ±400 | ±450 |

**Kiểm tra dữ liệu**: trong từng chỉ tiêu, trị số không giảm theo d, theo m và tăng theo cấp (script: 0 vi phạm). ⚠️ Fr cấp 8, m 25–40, d 1600–2500 in **190** (không thuộc dãy 180/200). ⚠️ Fr cấp 9 các hàng m > 10 có trị số lặp lại giữa hai khoảng d (160/160, 200/200, 224/224…) – chưa có nguồn thứ hai để đối chiếu.

**Liên hệ**: dạng đối tiếp **H, E** dùng cấp fa **II**; D – III; C – IV; B – V; A – VI. Khi dùng cấp fa không tương ứng, jn min′ = jn min − 0,68(fa′ − fa) (NĐT tr.270).

## 5. Yêu cầu đối với phôi bánh răng (NĐT Bảng 7.26, 7.27)
| Yếu tố | Cấp 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| Lỗ bánh răng | IT4 | IT5 | IT6 | IT7 | IT7 | IT8 | IT8 |
| Ngõng trục (bánh răng liền trục) | IT4 | IT5 | IT5 | IT6 | IT6 | IT7 | IT7 |
| Đường kính mặt trụ ngoài (đỉnh) | IT7 | IT7 | IT8 | IT8 | IT8 | IT9 | IT9 |
| Độ đảo hướng kính mặt trụ ngoài*, độ đảo mặt mút chuẩn, độ đảo hướng kính ngõng trục kiểm tra (µm; d tính bằng mm) | 0,01d + 5 | 0,016d + 10 | 0,016d + 10 | 0,025d + 15 | 0,025d + 15 | 0,04d + 25 | 0,04d + 25 |

\* Chỉ khi dùng mặt trụ ngoài làm chuẩn kiểm tra. Không dùng làm chuẩn thì dung sai đường kính đỉnh lấy theo kích thước tự do (phân bố như trục cơ sở; bánh răng trong như lỗ cơ sở). NĐT in "T8" ở cấp 10 lỗ – hiểu là **IT8**.

**Độ đảo mặt mút chuẩn FT** (Bảng 7.27) cho d = 100 mm, nhân với d/100:

| Cấp mức tiếp xúc | b ≤ 40 | 40–100 | 100–160 | 160–250 | 250–400 | 400–630 |
|---|---|---|---|---|---|---|
| 4 | 12 | 6 | 4 | 3 | 2,2 | 1,7 |
| 5 | 16 | 8 | 5,1 | 4 | 2,9 | 2,2 |
| 6 | 20 | 10 | 6,4 | 5 | 3,8 | 2,8 |
| 7 | 24 | 12 | 8 | 6 | 4,5 | 3,4 |
| 8 | 40 | 20 | 12,8 | 10 | 7,1 | 5,5 |
| 9 | 64 | 32 | 20 | 16 | 12 | 9 |
| 10 | 100 | 50 | 32 | 25 | 19,2 | 14 |

Ví dụ NĐT: d = 200, b = 50, cấp tiếp xúc 7 → FT = 12 × 200/100 = **24 µm**.

Chiều rộng vành răng b: miền dung sai h11…h14 (A02). Bản vẽ ghi thêm: mép vát hoặc bán kính đầu răng, nhám mặt răng và mặt phôi, sai lệch lỗ theo lắp ghép, kích thước then/then hoa (A07).

## 6. Lắp bánh răng trên trục (NĐT Bảng 7.28)
| Lắp ghép | Điều kiện chọn | Phạm vi sử dụng | Tháo lắp |
|---|---|---|---|
| H8/s7; H7/s6 | Tải nặng, va đập hoặc n > 30 vg/s; giữ vị trí ở mọi chế độ, chịu lực dọc trục lớn | Bánh răng cấp chậm hộp giảm tốc cỡ trung, lớn (kèm then); bánh nhỏ cố định | Ép nóng, ép nguội |
| H7/p6; H7/r6 | Mômen không lớn, cần mối ghép chắc chịu va đập, có kẹp chặt phụ | Bánh nhỏ ụ trước máy tiện; bạc li hợp răng trên trục hộp giảm tốc | Ép máy |
| H7/n6; H7/m6 | Định tâm chính xác khi tải va đập, ít tháo | Bánh nhỏ máy rèn, máy nghiền đá; bánh răng côn nhỏ hộp giảm tốc | Máy ép, búa, vam |
| **H7/k6; H7/js6; H8/k6** | **Phổ biến nhất** – cần tháo thường xuyên; tải điều hòa | **Bánh răng trụ và côn hộp giảm tốc** khi tải điều hòa; trục chính máy công cụ | Máy ép, búa gỗ |
| H7/h6; H8/h8; H8/h9; H9/h8 | Yêu cầu đồng tâm cao (H7/h6) hoặc không cao | Bánh nhỏ lắp trên trục máy cắt kim loại | Bằng tay |
| H7/g6 | Định vị dễ, thay thế, dịch chuyển dọc trục, định tâm chính xác | Bánh răng di trượt bộ biến tốc | Bằng tay |
| H7/f7; H8/f9; H8/e9 | Bánh răng dịch chuyển bằng tay hoặc quay tự do trên trục | Bánh quay tự do tốc độ trung bình (H7/f7), tốc độ lớn (H8/f9, H8/e9); bánh nhỏ li hợp | Bằng tay |
| H7/e8 | Moay ơ dài, cần trượt dễ | Khối bánh răng hành trình lùi hộp số ô tô tải | Bằng tay |

Chú thích NĐT: moay ơ thép có chiều dày từ rãnh then nhỏ hơn 2mt·√(z/20) thì **không dùng lắp có độ dôi**. Moay ơ gang: chiều dày ≈ 0,5d, chiều dài (1 … 1,5)d. Mối ghép dài nên chia hai bậc đường kính (chênh ≥ 1 mm). Kiểm lắp ghép bằng `scripts/fit_lookup.py` (A04).

## 7. Khoảng pháp tuyến chung W (NĐT Bảng 7.29)
- **W = m·cosα·[π(zn − 0,5) + z·invα] + 2·x·m·sinα**, invα = tgα − α (rad). Với α = 20°: W = m[2,9521(zn − 0,5) + 0,014005z] + 0,6840·x·m.
- Kiểm chứng: công thức cho đúng 9 trị số W1 đọc từ Bảng 7.29 (m = 1, z = 8…20), sai khác ≤ 0,00002 mm. (Cột zn thứ ba của bản in lệch một hàng ở z = 18–20.)
- Số răng đo zn **[KN]**: zn ≈ z·α/180° + 0,5 làm tròn (z = 10…18 → zn = 2; z = 19…27 → zn = 3). NĐT liệt kê nhiều phương án zn cho mỗi z.
- Chạy: `python scripts/gear_w.py 3 50` → zn = 6, W = 50,8110 mm. Bảng thông số ghi **W danh nghĩa và sai lệch giới hạn** (Ewms, Twm theo dạng đối tiếp – NĐT Bảng 7.19–7.25, **chưa đưa vào bộ** → dùng phần mềm thiết kế bánh răng hoặc tra NĐT).

## 8. Áp dụng trong phần mềm
- Inventor *Design Accelerator → Spur Gears*: chọn *Accuracy* theo **ISO 1328 / DIN 3961 / ANSI**, không có TCVN/GOST → chỉ dùng phần mềm để dựng hình; **cấp chính xác và dung sai ghi theo file này**. SolidWorks Toolbox gears tương tự.
- Bảng thông số (C07 §2.2) thêm các dòng: `Cấp chính xác 8-B TCVN 1067-84`; `Khoảng pháp tuyến chung W = … (zn = …)`; `Độ đảo hướng kính Fr = …` (tra §4.1); `Sai lệch bước ±fpt = …`; `Dung sai hướng răng Fβ = …`.
- Phôi: dung sai lỗ, đường kính đỉnh theo §5; độ đảo mặt mút chuẩn FT ghi bằng khung dung sai **↗** so với chuẩn lỗ (B01).
