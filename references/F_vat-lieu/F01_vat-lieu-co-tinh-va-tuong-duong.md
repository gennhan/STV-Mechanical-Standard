---
id: F01
title: Vật liệu kim loại – cơ tính và tính chất vật lý tham khảo (AISI theo Shigley, JIS theo MISUMI, gang ASTM), quy tắc ký hiệu và đối chiếu mác TCVN – AISI – JIS
nhom: F – Vật liệu
tieu_chuan: TCVN 1659:1975 (ký hiệu – qua C08/VK2); hệ AISI/SAE/UNS (Shigley 2–7); JIS (trị số trích MISUMI); ASTM A48 gang xám (Shigley A–24)
nguon:
  - "Shigley 10th ed., mục 2–7 (tr.56–57); Table A–5 (tr.1015), A–20 (tr.1048), A–21 (tr.1049–1050), A–22 (tr.1051), A–24 (tr.1054)"
  - "MISUMI Technical Data – Key Standard.pdf tr.625 (Physical and Mechanical Properties of Metal Materials)"
  - "C08 §5 (TCVN 1659:1975 theo VK2 tr.51–52)"
  - "Dữ liệu: data/material_props.csv (76 dòng)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: "verified ⚠️ bảng đối chiếu mác §6 là [KN] – không có tài liệu nguồn đối chiếu trực tiếp"
tu_khoa: [vật liệu, thép, C45, S45C, AISI 1045, SS400, CT38, SCM440, 4140, 40Cr, SUS304, gang xám, FC200, GX, gang cầu FCD, nhôm A7075, cơ tính, giới hạn bền, giới hạn chảy, độ cứng HB, môđun đàn hồi, mác tương đương]
---

# F01 – Vật liệu: cơ tính, tính chất vật lý, đối chiếu mác

> **Nguyên tắc dùng**: trị số trong file này là **trị số tham khảo để tính sơ bộ**. Tính toán chính thức dùng trị số của **chứng chỉ vật liệu/tiêu chuẩn mác** được chỉ định trên bản vẽ. Cơ tính phụ thuộc mạnh vào **trạng thái** (cán nóng, kéo nguội, thường hóa, tôi + ram) và **kích thước phôi** – luôn ghi trạng thái cùng mác.
> Ghi ô vật liệu trên bản vẽ theo TCVN: **C08 §5**.

## 1. Quy tắc ký hiệu (để đọc mác, không phải bảng tương đương)
| Hệ | Quy tắc | Nguồn |
|---|---|---|
| TCVN thép C chất lượng tốt | C + hàm lượng C trung bình (phần vạn): C45 ≈ 0,45 % C | C08 (VK2) |
| TCVN thép C thông thường | CT + giới hạn bền kéo nhỏ nhất (daN/mm²): CT38 → Rm ≥ 38 daN/mm² = 380 MPa (1 daN/mm² = 10 MPa) | C08 (VK2) |
| TCVN thép hợp kim | số đầu = C (phần vạn), sau nguyên tố là % (không ghi ≈ 1 %): 40Cr ≈ 0,40 % C, ~1 % Cr | C08 (VK2) |
| TCVN gang xám | GX bền kéo min – bền uốn min (daN/mm²): GX 15-32 | C08 (VK2) |
| AISI/SAE (UNS G) | 2 số đầu = nhóm thành phần (10 thép C thường, 11 thép dễ cắt, 41 Cr-Mo, 43 Ni-Cr-Mo, 51 Cr, 61 Cr-V, 86 Cr-Ni-Mo, 92 Mn-Si…); **2 số sau = C danh nghĩa (phần trăm × 100)**: 1040 = 0,40 % C (0,37–0,44 %) | Shigley 2–7 |
| AISI thép không gỉ (UNS S) | 3 số đầu theo AISI cũ: 2xx Cr-Ni-Mn; 3xx Cr-Ni (S30200 = "18-8"); 4xx Cr | Shigley 2–7 |
| ASTM gang xám (A48) | số hiệu = giới hạn bền kéo nhỏ nhất (kpsi): No.20 → Sut ≥ 20 kpsi ≈ 138 MPa | Shigley A–24 |
| JIS | S##C, SS, SCM, SCr, SUS, FC, FCD, A####: **quy tắc ký hiệu JIS chưa có trong tài liệu nguồn** – chỉ dùng như tên mác theo MISUMI ⚠️ | – |

## 2. Thép AISI – trị số ASTM tối thiểu, cỡ 18–32 mm (Shigley Table A–20)
Dùng được với hệ số thiết kế (E01) nếu vật liệu phù hợp ASTM A6/A568 hoặc được quy định trong đơn mua.

| AISI | Trạng thái | Sut (MPa) | Sy (MPa) | Giãn dài % | HB |
|---|---|---|---|---|---|
| 1006 | HR / CD | 300 / 330 | 170 / 280 | 30 / 20 | 86 / 95 |
| 1010 | HR / CD | 320 / 370 | 180 / 300 | 28 / 20 | 95 / 105 |
| 1015 | HR / CD | 340 / 390 | 190 / 320 | 28 / 18 | 101 / 111 |
| 1018 | HR / CD | 400 / 440 | 220 / 370 | 25 / 15 | 116 / 126 |
| 1020 | HR / CD | 380 / 470 | 210 / 390 | 25 / 15 | 111 / 131 |
| 1030 | HR / CD | 470 / 520 | 260 / 440 | 20 / 12 | 137 / 149 |
| 1035 | HR / CD | 500 / 550 | 270 / 460 | 18 / 12 | 143 / 163 |
| 1040 | HR / CD | 520 / 590 | 290 / 490 | 18 / 12 | 149 / 170 |
| **1045** | HR / CD | **570 / 630** | **310 / 530** | 16 / 12 | 163 / 179 |
| 1050 | HR / CD | 620 / 690 | 340 / 580 | 15 / 10 | 179 / 197 |
| 1060 | HR | 680 | 370 | 12 | 201 |
| 1080 | HR | 770 | 420 | 10 | 229 |
| 1095 | HR | 830 | 460 | 10 | 248 |

HR = cán nóng; CD = kéo nguội. Vùng hàn của thép kéo nguội trở về cơ tính cán nóng (E09).

## 3. Thép nhiệt luyện – trị số trung bình (Shigley Table A–21, trích)
| AISI | Trạng thái | Sut (MPa) | Sy (MPa) | Giãn dài % | HB |
|---|---|---|---|---|---|
| 1030 | Thường hóa / ủ | 521 / 430 | 345 / 317 | 32 / 35 | 149 / 137 |
| 1040 | Thường hóa / ủ | 590 / 519 | 374 / 353 | 28 / 30 | 170 / 149 |
| 1040 | Tôi dầu + ram 425 °C / 650 °C | 758 / 634 | 552 / 434 | 21 / 29 | 241 / 192 |
| 1050 | Thường hóa / ủ | 748 / 636 | 427 / 365 | 20 / 24 | 217 / 187 |
| 1050 | Tôi nước + ram 425 °C / 650 °C | 1090 / 717 | 793 / 538 | 13 / 28 | 444 / 235 |
| 4130 | Thường hóa / ủ | 670 / 560 | 436 / 361 | 25 / 28 | 197 / 156 |
| **4140** | Thường hóa / ủ | 1020 / 655 | 655 / 417 | 18 / 26 | 302 / 197 |
| **4140** | Tôi dầu + ram 425 / 540 / 650 °C | 1250 / 951 / 758 | 1140 / 834 / 655 | 13 / 18 / 22 | 370 / 285 / 230 |
| 4340 | Tôi dầu + ram 425 / 540 / 650 °C | 1470 / 1170 / 965 | 1360 / 1080 / 855 | 10 / 13 / 19 | 430 / 360 / 280 |

Số liệu Q&T lấy từ **một mẻ** thép, mẫu Ø12,8 mm gia công từ phôi tròn 1 in – trị số thực của chi tiết lớn sẽ thấp hơn (độ thấm tôi). Các nhiệt độ ram khác: Shigley A–21 đầy đủ (`data/material_props.csv` có các dòng trích).

## 4. Vật liệu JIS – trị số tham khảo (MISUMI tr.625)
| Mác JIS | Trạng thái | Giới hạn chảy (MPa) | Giới hạn bền (MPa) | HB |
|---|---|---|---|---|
| S20C | thường hóa (N) | 245 | 402 | 116–174 |
| S30C | N / tôi + ram (H) | 284 / 333 | 471 / 539 | 137–197 / 152–212 |
| **S45C** | N / H | **343 / 490** | **569 / 686** | 167–229 / 201–269 |
| SS400 | – | 216 | 402–510 | – |
| SCM420 | – | – | 932 | 262–352 |
| SCM435 | – | 785 | 932 | 269–331 |
| SUS303 / SUS304 | – | 206 | 520 | ≤ 187 / ≤ 200 |
| FC200 / FC250 / FC300 / FC350 | đúc | – | 200 / 250 / 300 / 350 | ≤ 223 / ≤ 241 / ≤ 262 / ≤ 277 |
| FCD400 / FCD450 / FCD500 | đúc | 250 / 280 / 320 | 400 / 450 / 500 | ≤ 201 / 143–217 / 170–241 |
| A2014-T4 / A2017-T4 / A7075-T6 | – | 245 / 196 / 471 | 412 / 353 / 539 | – |

**Tính chất vật lý** (MISUMI tr.625; E, G ×10³ N/mm²; α ×10⁻⁶/K):

| Vật liệu | Khối lượng riêng (g/cm³) | E | G | Dẫn nhiệt W/(m·K) | α |
|---|---|---|---|---|---|
| Thép C thấp (0,08–0,12 % C) | 7,86 | 206 | 79 | 57–60 | 11,3–11,6 |
| Thép C trung bình (0,40–0,50 % C) | 7,84 | 205 | 82 | 44 | 10,7 |
| Thép C cao (0,8–1,6 % C) | 7,81–7,83 | 196–202 | 80–81 | 37–43 | 9,6–10,9 |
| Thép Cr-Mo SCM440 | 7,83 | – | – | 42,7 | 12,3 |
| Không gỉ mactenxit SUS410 | 7,80 | 200 | – | 24,9 | 9,9 |
| Không gỉ austenit SUS304 | 8,03 | 197 | 73,7 | 15 | 17,3 |
| Thép dụng cụ SKD6 | 7,75 | 206 | 82 | 42,2 (373 K) | 10,8 |
| Gang xám FC | 7,05–7,3 | 73,6–127,5 | 28,4–39,2 | 44–58,6 | 9,2–11,8 |
| Gang cầu FCD | 7,10 | 161 | 78 | 33,5–37,7 | 10 |
| Đura A2017-T4 | 2,79 | 69 | – | 201 | 23,4 |
| A2024-T4 | 2,77 | 74 | 29 | 121 | 23,2 |
| A7075-T6 | 2,80 | 72 | 28 | 130 | 23,6 |
| Nhôm đúc ADC12 | 2,70 | 72 | – | 100 | 21,0 |
| Kẽm đúc ZDC-2 | 6,60 | 89 | – | 113 | 27,4 |

Hằng số đàn hồi dùng trong tính toán E03–E09: Shigley Table A–5 (thép các-bon E = 207 GPa, ν = 0,292 – E05 §6).

## 5. Gang xám ASTM A48 – trị số điển hình (Shigley Table A–24a, đổi ×6,895)
| ASTM No. | Sut (MPa) | Suc nén (MPa) | Ssu cắt (MPa) | Se* (MPa) | HB | Kf |
|---|---|---|---|---|---|---|
| 20 | 152 | 572 | 179 | 69 | 156 | 1,00 |
| 25 | 179 | 669 | 221 | 79 | 174 | 1,05 |
| 30 | 214 | 752 | 276 | 97 | 201 | 1,10 |
| 35 | 252 | 855 | 334 | 110 | 212 | 1,15 |
| 40 | 293 | 965 | 393 | 128 | 235 | 1,25 |
| 50 | 362 | 1131 | 503 | 148 | 262 | 1,35 |
| 60 | 431 | 1293 | 610 | 169 | 302 | 1,50 |

\* Mẫu đánh bóng hoặc gia công. Gang chịu nén tốt hơn kéo nhiều lần → tính theo tiêu chí Coulomb-Mohr/Mohr sửa đổi (E01), không dùng von Mises.

## 6. Đối chiếu mác gần tương đương ⚠️ [KN]
**Không có tài liệu nguồn trong bộ sưu tập đối chiếu trực tiếp TCVN – JIS – AISI.** Bảng dưới chỉ ghép theo **cùng hàm lượng C danh nghĩa/nhóm hợp kim** (đọc từ quy tắc ký hiệu §1) hoặc **cùng giới hạn bền kéo danh nghĩa** (gang), để định hướng tra cứu. **Không thay mác trên bản vẽ dựa vào bảng này**; khi thay thế vật liệu phải đối chiếu thành phần hóa học và cơ tính theo tiêu chuẩn mác gốc và được người có thẩm quyền duyệt.

| Nhóm | TCVN | AISI/SAE | JIS | Căn cứ ghép |
|---|---|---|---|---|
| Thép C ~0,20 % | C20 | 1020 | S20C [KN] | C danh nghĩa (TCVN, AISI theo §1); JIS [KN] |
| Thép C ~0,30 % | C30 | 1030 | S30C [KN] | như trên |
| **Thép C ~0,45 %** | **C45** | **1045** | **S45C** [KN] | như trên |
| Thép C ~0,50 % | C50 [KN – C08 không liệt kê] | 1050 | – | như trên |
| Thép Cr ~0,40 % C | 40Cr | 5140 [KN] | SCr440 [KN] | nhóm Cr + C danh nghĩa |
| Thép Cr-Mo ~0,40 % C | 40CrMo [KN] | 4140 | SCM440 [KN] | nhóm 41 = Cr-Mo (Shigley) |
| Không gỉ 18-8 | (12X18H10T theo GOST – ngoài phạm vi) | 304 | SUS304 [KN] | số AISI trùng tên JIS |
| Thép kết cấu thông thường | CT38 (Rm ≥ 380 MPa) | – | SS400 (Rm 402–510 MPa) | **chỉ tương đương về mức bền**, quy tắc khác nhau [KN] |
| Gang xám ~200 MPa | GX 20-40 [KN] | ASTM No.30 (≥ 207 MPa) | FC200 (200 MPa) | giới hạn bền kéo danh nghĩa (§1) |
| Gang xám ~250 MPa | GX 25-45 [KN] | ASTM No.35 (≥ 241 MPa) | FC250 (250 MPa) | như trên |

So sánh cùng nhóm 0,45 % C: 1045 cán nóng Sy = 310 MPa (Shigley, ASTM min) – S45C thường hóa 343 MPa (MISUMI) – 1045 kéo nguội 530 MPa – S45C tôi + ram 490 MPa. Chênh lệch chủ yếu do **trạng thái** → chọn trị số theo trạng thái thực ghi trên bản vẽ.

## 7. Áp dụng phần mềm
- **Inventor 2021**: tạo *Material Library* riêng của cơ quan với tên theo TCVN (vd. "Thép C45 – thường hóa"), nhập E, ν, ρ, Sy, Sut từ bảng đã chọn trạng thái; không dùng tên vật liệu AISI/JIS có sẵn mà ghi TCVN trên khung tên khi mác thực là TCVN.
- **SolidWorks 2024**: *Custom Materials* tương tự; `$PRP:"Material"` lên khung tên (C08).
- Script và dữ liệu: `data/material_props.csv` (cột he, mac, trang_thai, Sut_MPa, Sy_MPa, HB, do_gian_dai_pct, loai_tri_so, nguon) – lọc theo `mac` và `trang_thai` trước khi dùng cho E01–E09.
