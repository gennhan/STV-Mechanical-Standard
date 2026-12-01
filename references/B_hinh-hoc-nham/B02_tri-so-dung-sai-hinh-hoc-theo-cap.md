---
id: B02
title: Trị số dung sai hình dạng và vị trí theo cấp chính xác 3…12 – độ phẳng, thẳng, trụ, tròn, song song, vuông góc, nghiêng, đảo, đồng trục, đối xứng; chọn cấp theo IT và theo chức năng
nhom: B – Hình học và nhám
tieu_chuan: TCVN 384-93 / TCVN 10217 [KN] (≈ GOST 24643-81) – trị số theo cấp chính xác; ký hiệu theo TCVN 5906 / ISO 1101 (B01)
nguon:
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn, Ch.2: Bảng 2.7 (tr.87), 2.8 (tr.88), 2.9 (tr.88–89), 2.11 (tr.91), 2.12, 2.13 (tr.92), 2.15 (tr.95), 2.16 (tr.96), 2.18 (tr.99), 2.21 (tr.106), 2.22 (tr.107) – đọc ảnh 150–200 dpi"
  - "Dữ liệu máy đọc: data/geom_tol_grade.csv; script: scripts/geom_tol.py"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
du_lieu_may: [data/geom_tol_grade.csv]
tu_khoa: [dung sai hình dạng, dung sai vị trí, cấp chính xác hình học, độ phẳng, độ thẳng, độ trụ, độ tròn, độ song song, độ vuông góc, độ nghiêng, độ đảo hướng kính, độ đảo mặt mút, độ đồng trục, độ đối xứng, độ giao trục, vị trí, TCVN 384, GOST 24643, chọn cấp]
---

# B02 – Trị số dung sai hình học theo cấp chính xác

> Ký hiệu, khung dung sai, chuẩn: **B01**. File này cho **trị số** để điền vào khung. Không lấy trị số từ trí nhớ: tra bảng hoặc chạy `python scripts/geom_tol.py <nhóm> <D> <cấp>`.

## 1. Kích thước danh nghĩa dùng để tra (chú thích các bảng NĐT)
| Dung sai | Kích thước danh nghĩa để tra |
|---|---|
| Phẳng, thẳng | **Chiều dài danh nghĩa của phần chuẩn**. Không cho phần chuẩn thì lấy **chiều dài lớn của bề mặt** hoặc **đường kính lớn của mặt mút** |
| Trụ, tròn, prôfin mặt cắt dọc | **Đường kính danh nghĩa** của bề mặt |
| Song song, vuông góc, nghiêng | Chiều dài phần chuẩn; không cho thì chiều dài của **toàn bộ bề mặt khảo sát** (song song: chiều dài của **cạnh lớn**) |
| Đảo mặt mút | Đường kính cho trước hoặc **đường kính lớn** của mặt mút. Đảo mặt mút toàn phần: đường kính lớn của mặt mút |
| Đảo hướng kính (và toàn phần) | Đường kính danh nghĩa của bề mặt khảo sát |
| Đồng trục, đối xứng, giao trục | Đường kính bề mặt quay khảo sát, hoặc kích thước giữa các bề mặt tạo phần tử đối xứng. **Không quy định chuẩn thì tra theo phần tử có kích thước lớn hơn** |

**Lưu ý quan trọng** (Bảng 2.21): đồng trục, đối xứng, giao trục ở bảng 2.4 là **dung sai tính theo đường kính** (Ø). Ghi trên khung dung sai theo ISO 1101 là **vùng Ø** (đồng trục) hoặc **toàn chiều rộng vùng** (đối xứng) – trùng ý nghĩa với "tính theo đường kính". Nếu tài liệu cũ ghi "theo bán kính" thì trị số bằng **½** trị số bảng.

## 2. Bảng trị số (µm)
### 2.1 Độ phẳng, độ thẳng (NĐT Bảng 2.7)

| Trên | Đến | Cấp 3 | Cấp 4 | Cấp 5 | Cấp 6 | Cấp 7 | Cấp 8 | Cấp 9 | Cấp 10 | Cấp 11 | Cấp 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 0,6 | 1 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 |
| 10 | 16 | 0,8 | 1,2 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 |
| 16 | 25 | 1 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 |
| 25 | 40 | 1,2 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 |
| 40 | 63 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 |
| 63 | 100 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 |
| 100 | 160 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 |
| 160 | 250 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 |
| 250 | 400 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 |
| 400 | 630 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 |
| 630 | 1000 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 |
| 1000 | 1600 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 |
| 1600 | 2500 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 |
| 2500 | 4000 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 |
| 4000 | 6300 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 | 1000 |
| 6300 | 10000 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 | 1200 |

### 2.2 Độ trụ, độ tròn, prôfin mặt cắt dọc (NĐT Bảng 2.11)

| Trên | Đến | Cấp 3 | Cấp 4 | Cấp 5 | Cấp 6 | Cấp 7 | Cấp 8 | Cấp 9 | Cấp 10 | Cấp 11 | Cấp 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0,8 | 1,2 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 |
| 3 | 10 | 1 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 |
| 10 | 18 | 1,2 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 |
| 18 | 30 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 |
| 30 | 50 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 |
| 50 | 120 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 |
| 120 | 250 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 |
| 250 | 400 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 |
| 400 | 630 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 |
| 630 | 1000 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 |
| 1000 | 1600 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 |
| 1600 | 2500 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 |

### 2.3 Độ song song, độ vuông góc, độ nghiêng, độ đảo mặt mút và mặt mút toàn phần (NĐT Bảng 2.15)

| Trên | Đến | Cấp 3 | Cấp 4 | Cấp 5 | Cấp 6 | Cấp 7 | Cấp 8 | Cấp 9 | Cấp 10 | Cấp 11 | Cấp 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 1 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 |
| 10 | 16 | 1,2 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 |
| 16 | 25 | 1,6 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 |
| 25 | 40 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 |
| 40 | 63 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 |
| 63 | 100 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 |
| 100 | 160 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 |
| 160 | 250 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 |
| 250 | 400 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 |
| 400 | 630 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 |
| 630 | 1000 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 |
| 1000 | 1600 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 |
| 1600 | 2500 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 | 1000 |
| 2500 | 4000 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 | 1200 |
| 4000 | 6300 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 | 1000 | 1600 |
| 6300 | 10000 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 | 1200 | 2000 |

### 2.4 Độ đảo hướng kính (và toàn phần); độ đồng trục, độ đối xứng, độ giao trục **tính theo đường kính** (NĐT Bảng 2.21)

| Trên | Đến | Cấp 3 | Cấp 4 | Cấp 5 | Cấp 6 | Cấp 7 | Cấp 8 | Cấp 9 | Cấp 10 | Cấp 11 | Cấp 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 2 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 |
| 3 | 10 | 2,5 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 |
| 10 | 18 | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 |
| 18 | 30 | 4 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 |
| 30 | 50 | 5 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 |
| 50 | 120 | 6 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 |
| 120 | 250 | 8 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 |
| 250 | 400 | 10 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 |
| 400 | 630 | 12 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 |
| 630 | 1000 | 16 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 | 1000 |
| 1000 | 1600 | 20 | 30 | 50 | 80 | 120 | 200 | 300 | 500 | 800 | 1200 |
| 1600 | 2500 | 25 | 40 | 60 | 100 | 160 | 250 | 400 | 600 | 1000 | 1600 |

**Kiểm tra dữ liệu** (script): trong mỗi hàng, trị số tăng theo cấp với công bội ≈ 1,6 (dãy R5/R10); mọi trị số thuộc dãy 1–1,2–1,6–2–2,5–3–4–5–6–8 × 10ⁿ; các cột tăng dần theo kích thước. Bảng 2.15 = Bảng 2.7 lệch một cấp; Bảng 2.21 ≈ 2 × Bảng 2.11.

## 3. Chọn cấp chính xác hình học
### 3.1 Theo cấp dung sai kích thước (NĐT Bảng 2.12) – dùng cho dung sai hình dạng
| Độ chính xác hình học tương đối | IT1 | IT2 | IT3 | IT4 | IT5 | IT6 | IT7 | IT8 | IT9 | IT10 | IT11 | IT12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Thường** (A ≈ 60 % IT) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | – | – |
| **Hơi cao** (B ≈ 40 %) | – | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | – |
| **Cao** (C ≈ 25 %) | – | – | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| **Đặc biệt cao** | – | – | – | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

Các phần trăm trong ngoặc là **[KN]** (theo GOST 24643 – mức A, B, C), không có trong NĐT.
- **Mặc định cho skill [KN]**: bề mặt lắp ghép **IT6–IT7 → dùng mức "Thường" hoặc "Hơi cao"**. Ví dụ Ø40h6 (IT6 = 16 µm): mức "Thường" → độ trụ cấp 6 = **8 µm**; mức "Hơi cao" → cấp 5 = **5 µm** (Bảng 2.2, khoảng 30–50 mm). Dung sai hình dạng **không được lớn hơn dung sai kích thước**.
- Chỗ lắp ổ lăn: dùng quy tắc riêng của A06 (độ trụ ≤ ¼ hoặc ½ dung sai đường kính; độ đảo vai theo Bảng 3.7).

### 3.2 Quan hệ dung sai phẳng/thẳng với dung sai kích thước giữa hai bề mặt (NĐT Bảng 2.8)
| Dung sai kích thước Td (µm) | Thường | Cao | Rất cao |
|---|---|---|---|
| 3 – 5 | 2,5 | 1,6 | 1,0 |
| > 5 – 8 | 4,0 | 2,5 | 1,6 |
| > 8 – 12 | 6 | 4 | 2,5 |
| > 12 – 20 | 10 | 6 | 4 |
| > 20 – 30 | 16 | 10 | 6 |
| > 30 – 50 | 25 | 16 | 10 |
| > 50 – 80 | 40 | 25 | 16 |
| > 80 – 120 | 60 | 40 | 25 |
| > 120 – 200 | 100 | 60 | 40 |
| > 200 – 300 | 160 | 100 | 60 |
| > 300 – 500 | 250 | 160 | 100 |
| > 500 – 800 | 400 | 250 | 160 |
| > 800 – 1200 | 600 | 400 | 250 |
| > 1200 – 2000 | 1000 | 600 | 400 |
| > 2000 – 3000 | 1600 | 1000 | 600 |

Ví dụ: chiều dày tấm 20 h11 (Td = 130 µm) → độ phẳng thường **100 µm**, cao 60 µm.

### 3.3 Theo chức năng và phương pháp gia công (NĐT Bảng 2.9, 2.13, 2.16, 2.18, 2.22)
| Cấp | Phẳng (2.9) | Trụ (2.13) | Song song (2.16) | Vuông góc, đảo mặt mút (2.18) | Đồng trục, đảo hướng kính (2.22) | Gia công |
|---|---|---|---|---|---|---|
| **3–4** | Bề mặt đo, thước kiểm, tấm kiểm phẳng; sống trượt máy chính xác cao | Đường lăn, chỗ lắp ổ lăn độ chính xác rất cao; pittông, van trượt thủy lực áp suất cao | Sống dẫn máy công cụ chính xác cao; bề mặt thước kiểm, căn mẫu | Sống dẫn chính máy chính xác cao; thước ke vuông; vai trục lắp ổ chính xác đặc biệt cao | Trục chính máy công cụ; vòng lỗ ổ lăn; ngõng lắp bánh răng chính xác cao | Mài nghiền, mài khôn, cạo, tiện tinh mỏng |
| **5–6** | Sống dẫn, bàn máy chính xác thường; mặt chuẩn đồ gá chính xác cao; mặt ghép bơm bánh răng | **Chỗ lắp ổ lăn chính xác thường**; ngõng trục khuỷu; xilanh – pittông thủy lực áp suất thấp, trung bình | Mặt làm việc máy chính xác thường; **đường tâm lỗ hộp truyền động bánh răng chính xác cao**; mặt mút ổ lăn chính xác cao | Mặt mút thân hộp, bánh răng; **vai trục và vành tì lỗ hộp có ổ lăn chính xác cao**; mặt bích trục | Bạc máy công cụ chính xác cao; vòng ổ lăn chính xác thường; **trục lắp bánh răng chính xác cao** | Mài, mài khôn, tiện tinh, doa tinh mỏng, chuốt |
| **7–8** | Sống dẫn máy ép, máy bơm hơi; mặt đỡ thân ổ, thân động cơ; **mặt phân nửa hộp giảm tốc**, mặt bích | Ổ trượt tuabin, động cơ chậm, **hộp giảm tốc**; xilanh, pittông ô tô | Mặt mút tì của nắp và vòng ổ lăn chính xác thường; **tâm lỗ hộp bánh răng chính xác thường**; mặt bích làm kín van | **Vai trục và vành tì lỗ hộp lắp ổ lăn chính xác thường**; mặt mút bạc; tâm lỗ hộp giảm tốc bánh răng côn | Lưỡi cắt dao khoét, doa; ngõng trục khuỷu diesel; lỗ thân ổ bơm, tuabin trung bình; trục truyền động dài đến 1000 mm | Mài thô, tiện, phay, bào, chuốt, doa |
| **9–10** | Mặt nối ghép xà ngang, ống dẫn; mặt bích có đệm mềm; mặt tì thân máy trên đệm giảm chấn | Ổ trượt tốc độ và áp lực nhỏ; vòng găng diesel | Mặt mút nắp ổ máy hạng nặng; tâm trục tời, truyền dẫn bằng tay | Mặt mút ổ của tời, truyền dẫn bằng tay; đường tâm vít cấy với mặt tì trong động cơ | Lưỡi cắt bàn ren, mũi khoan, dao phay; ngõng lắp bánh răng chính xác thấp; trục truyền dài 1000–4000 mm | Phay, bào, tiện, khoan, đúc áp lực |

Nội dung bảng là tóm lược phạm vi sử dụng trong NĐT; chi tiết xem các bảng gốc.

## 4. Dung sai vị trí lỗ lắp bu lông, vít **[KN – theo ISO 2692 / ASME Y14.5, không có trong nguồn của bộ]**
- **Mối ghép bu lông xuyên qua (cả hai chi tiết có lỗ trơn)**: T = Dlỗ min − dbulông max. Mỗi chi tiết được dung sai vị trí Ø**T** (với Ⓜ).
- **Mối ghép vít vặn vào lỗ ren (một chi tiết có ren)**: T = (Dlỗ min − dvít max) / 2 cho mỗi chi tiết.
- Ví dụ: vít M8, lỗ trơn Ø9 (D02 mức trung bình): vặn vào lỗ ren → T = (9 − 8)/2 = **Ø0,5** cho cả lỗ trơn và lỗ ren, ghi `⌖ Ø0,5 Ⓜ A B C`.
- Lỗ ren nên dùng **vùng dung sai chiếu Ⓟ** (chiều dài chiếu = chiều dày chi tiết lắp vào) khi cần chắc chắn vít lắp được.

## 5. Áp dụng trong phần mềm
- Lấy trị số: `python scripts/geom_tol.py tron 40 6` (8 µm). Ghi trên khung dung sai bằng mm, dấu phẩy: `○ 0,008`.
- Inventor: *Annotate → Feature Control Frame*; SolidWorks: *Geometric Tolerance*. Trị số nhập theo mm, đơn vị bản vẽ mm. Kiểm tra số thập phân hiển thị (Inventor *Precision*; SolidWorks *Document Properties → Units*) để không bị làm tròn 0,008 thành 0,01.
- Quy trình gợi ý: (1) xác định chức năng bề mặt → cấp theo §3.3; (2) kiểm tra không vượt dung sai kích thước (§3.1, §3.2); (3) tra trị số §2; (4) ghi khung theo B01; (5) kiểm checklist C10 mục B.
