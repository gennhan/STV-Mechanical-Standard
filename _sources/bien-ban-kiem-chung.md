---
title: Biên bản kiểm chứng dữ liệu – Đợt 1, 2, 3
ngay: 2026-12 (lập 30/11/2026)
pham_vi: data/*.csv, scripts/*.py, các bảng số trong nhóm A, B, D, E, F
---

# Biên bản kiểm chứng – Đợt 1

## 1. Dữ liệu dung sai (IT, sai lệch cơ bản, Δ)

**Nguồn chép gốc**: NĐT Bảng 1.4 (tr.11), 1.5 (tr.17–18), 1.7 (tr.20–21). Đọc ảnh trang ở 130–300 dpi. Ô mờ (hàng 315–400 của Bảng 1.4) đọc lại ở 300 dpi.

**Kết quả kiểm chứng tự động** (`_sources/verify_all.py`, chạy 30/11/2026):

| # | Phép kiểm | Số ô/phép so | Sai |
|---|---|---|---|
| 1 | IT5–IT18 so công thức ISO 286 (i = 0,45∛D + 0,001D; I = 0,004D + 2,1). Bỏ khoảng ≤3 mm (không tính theo công thức, đã có Shigley xác nhận) | toàn bảng | Lệch lớn nhất 9,2 % (quy tròn). Không ô nào > 10 % |
| 2a | Δ = ITn − IT(n−1) (IT3…IT8, 3–500 mm) | 72 | **0** |
| 2b | Lỗ = −(trục cùng chữ) cho A…G, K/M/N (≤IT8, phần gốc), P…ZC (>IT7) | 544 cặp | **0** |
| 3a | Shigley Bảng A-11 (IT6–IT11, 0–400 mm) | 72 | **0** |
| 3b | Shigley Bảng A-12 (c, d, f, g, h, k, n, p, s, u; 0–400 mm) | 230 | **0** |
| 4a | Misumi tr.610 (JIS B0401) – trục d8, d9, e7, e8, e9, f6, f7, f8, g5, g6, h5…h9 (3–500 mm) | 360 | **0** |
| 4b | Misumi tr.612 – lỗ E7, E8, E9, F6, F7, F8, G6, G7, H5…H10 (3–500 mm) | 336 | **0** |

**Kiểm chứng thủ công** (đọc văn bản Misumi tr.611 và tr.613, so với `fit_lookup.py`):
- Trục js5, js6, js7, j5, j6, k5, k6, m5, m6, n6, p6, r6 tại 12 nhóm kích thước 3–500 mm (gồm các khoảng con của r6): **khớp 100 %**.
- Lỗ JS6, JS7, J6, J7, K6, K7, M6, M7, N6, N7, P7, R7 tại 12 nhóm 3–500 mm: **khớp 100 %**, gồm cả trường hợp đặc biệt **M6 khoảng 250–315 = −9/−41 µm**.

**Kiểm bằng ví dụ trong sách**:
| Ví dụ | Nguồn | Script | Kết quả |
|---|---|---|---|
| Ø30f7 = −0,020 / −0,041 | VK2 tr.14 | −0,020 / −0,041 | Khớp |
| Ø18H7 = +0,018 / 0 ; 12e8 = −0,032 / −0,059 | VK2 tr.14 | như sách | Khớp |
| Ø30F7 = +0,041 / +0,020 ; Ø30h6 = 0 / −0,013 | VK2 H.7-10 | như sách | Khớp |
| 34 H11/c11: c11 = −0,120 / −0,280 | SH Ví dụ 7-7 | như sách | Khớp |

**Kiểm độ bền script**: 28 chữ trục + 28 chữ lỗ × IT1–IT18 × 52 kích thước → 42 346 phép tính thành công, 10 070 từ chối có lý do (miền không quy định), **0 lỗi bất thường**. Mọi kết quả thỏa ES − EI = IT.

## 2. Bảng khác
| Bảng | Nguồn | Cách kiểm | Ghi chú |
|---|---|---|---|
| Lắp ghép ưu tiên hệ lỗ/hệ trục (A04) | NĐT Bảng 1.9, 1.10 | Đọc ảnh 200 dpi, xác định khung đậm | 17 + 10 lắp ghép. Phân nhóm lỏng/trung gian/chặt tính bằng script |
| Các kiểu lắp ghép thường dùng (A04 §2.1) | VK2 Bảng 7-2 | Đọc ảnh 170 dpi | – |
| Dung sai chung ISO 2768 (A05) | Misumi tr.604 (JIS B0405/B0419) | Đọc văn bản + ảnh trang | ⚠️ Bảng "độ vuông góc" bị Misumi đặt tên nhầm. ⚠️ Độ đối xứng cấp K ≤300 mm: Misumi 0,5, hiểu biết ISO 0,6 → **chưa có nguồn thứ hai** |
| Dãy Ra, Rz, chiều dài chuẩn, 14 cấp nhám (B03) | NĐT Bảng 2.24–2.27; VK2 Bảng 7-6 | Đọc ảnh, phóng to 300 dpi phần chữ đậm (trị số ưu tiên) | – |
| Nhám – cấp chính xác – phương pháp gia công (B03 §8) | NĐT Bảng 2.29 | Đọc ảnh 125 dpi | Đã sửa 2 lỗi in rõ ràng. ⚠️ Dòng phay thô dao phay trụ (2,5–5,0) nghi in sai – không dùng |
| Nhám theo chức năng bề mặt (B03 §7) | NĐT Bảng 2.30 | Đọc ảnh | – |
| Khung tên TCVN 3821-83 (C01) | VK2 H.8-44 | Đọc ảnh 220 dpi | 185 × 55 mm. Lề trái 20, lề khác 5 |
| Tỉ lệ, chiều rộng nét, nhóm nét, kích thước chữ (C02) | VK1 Bảng 1-2, tr.10; VQT Bảng 1.4, 2.5, 3.1 | Đọc ảnh | – |

## 3. Hạn chế đã biết
- VQT (Vẽ KT theo tiêu chuẩn quốc tế) **thiếu Ch.11–23** trong bản PDF. Phần ghi kích thước/dung sai/GD&T/nhám dùng NĐT, VK1, VK2, Shigley thay thế.
- Đường dẫn menu phần mềm (S01, S02) **chưa xác minh trên máy người dùng** → trạng thái draft.
- Bảng ký hiệu ghi đơn giản lỗ TCVN 4368-86 (VK2 Bảng 8-1): bản scan không đọc được rõ nét → chưa chép mẫu ký hiệu.
- Sai lệch cơ bản cho D > 500 mm (NĐT Bảng 1.6, 1.8) chưa đưa vào Đợt 1.

## 5. Đợt 2 – kiểm chứng dữ liệu (30/11/2026)
Kết quả chạy `verify_all.py` (mục 5–10 mới): **TỔNG SỐ Ô SAI: 0**.

| Dữ liệu | Nguồn chính | Cách kiểm | Kết quả / ghi chú |
|---|---|---|---|
| Ren hệ mét – d, bước (D01, `metric_thread.csv`) | VK1 PL-1 (TCVN 2247-77) | Đọc ảnh 200 dpi, phóng to 3 vùng | 49 hàng. d2, d3, D1, As tính lại bằng công thức; As so Shigley T8-1 (21 cỡ) sai khác < 1 %. ⚠️ Dãy 3 cỡ (32), 35 khác ISO 261 – đã ghi chú |
| Bu lông sáu cạnh, vít lục giác chìm (D02) | Misumi tr.614–615 | So tự động văn bản trích PDF (16 cột) | 0 sai. Giác M10 = 16, M12 = 18 (ISO hiện hành) |
| Lỗ trơn, khoét trụ (D02) | Misumi bảng lỗ SHCS | So tự động (4 cột) | 0 sai. Cột lỗ tinh = d1 vòng đệm TCVN 2061 (trùng ISO 273 tinh). Cột ISO 273 trung bình/thô gắn [KN] |
| Đai ốc (D02) | Shigley A-31 | Đọc văn bản | Chiều cao thường trùng ISO 4032 [KN] |
| Vòng đệm (D02) | VK1 PL-10 (TCVN 2061-77) | Đọc ảnh 110 dpi | Khác ISO 7089 ở vài cỡ → ghi rõ, mô hình dùng ISO 7089 từ thư viện |
| Then bán nguyệt t1, t2 (D03) | VK1 PL-20 | Ảnh 220 dpi + **kiểm hình học** khe đỉnh t2 − (h − t1) | 3 hàng không thỏa (2,5×3,7×10; 6×9×22; 8×11×25) → gắn ⚠️, khuyên không dùng. Sửa lỗi in 1×5×13 → 3×5×13, dải "20 − 20" → 20 − 22 |
| Chốt trụ, chốt côn (D04) | VK1 PL-21 | Ảnh 160 dpi | ⚠️ "102" ở hàng d = 50 nghi in sai (không thuộc dãy l) |
| Vòng chặn JIS B2804 (D05) | Misumi tr.622–623 | Render 130 dpi trên máy, cắt phóng to từng cột ô gộp; **kiểm chéo dung sai d2 = IT11/12/13, m = IT13 bằng fit_lookup**; m − t theo quy luật | Kiểm chéo phát hiện và sửa 4 ranh giới ô gộp đọc nhầm ban đầu (trục d1 = 11, 18, 19: d2 −0,11; trục d1 = 50: m = 2,2; lỗ d1 = 48: d2 +0,30). Sau sửa: 89 hàng, 0 sai |
| Ổ bi đỡ (D06) | NSK B8, Misumi tr.624, Shigley T11-2, T11-3 | Hợp nhất bằng script, báo xung đột d/D/B | 84 ổ, 0 xung đột giữa các nguồn |
| Dãy kích thước Ra (D07) | NĐT Bảng 1.1 | Ảnh tr.7 120 dpi | 120 giá trị; Ra5 ⊂ Ra10 ⊂ Ra20 ⊂ Ra40 đúng. Ghi chú: thập kỷ 100 và 1000 không phải ×10 thập kỷ 10 |
| Môđun bánh răng (C07) | VK1 tr.120 | OCR sai dãy 2 → đọc lại ảnh 130 dpi | Dãy 1, dãy 2 đúng TCVN 2257-77 |
| Ký hiệu hàn ISO 2553 (C06) | VQT Bảng 7.1–7.5 | Ảnh 80 dpi | Mô tả hình ký hiệu bằng lời. ⚠️ Hình mối hàn so le, dấu hàn thiếc/dán đọc từ scan |
| Bảng kê TCVN 3824 (C09) | VK2 H.9-16, H.9-17 | Ảnh 100 dpi | Cột 6/8/8/70/63/10/22 mm (tờ riêng), 10/25/45/10/25/25 mm (trên bản vẽ) |

**Kiểm cấu trúc**: 28 file references có frontmatter; kiểm bảng Markdown (số cột từng hàng, không có `|` trong code span): 0 lỗi.

## 6. Hạn chế đã biết – Đợt 2
- Chưa có nguồn: vòng đệm ISO 7089, rãnh thoát dao TCVN 2034-77, cỡ lỗ tâm theo đường kính trục, ổ côn, ổ bi đỡ chặn, ổ 60xx d > 75, dung sai ren 6H/6g chi tiết (A09 – Đợt 3).
- Đường kính mũi khoan lỗ ren là quy tắc d − P [KN], chưa đối chiếu bảng ISO 2306.
- S01, S02 vẫn draft; mục "Áp dụng trong phần mềm" của các file Đợt 2 dùng tên lệnh thông dụng, cần xác minh khi Inventor rảnh.
- Các ảnh render `rr-23.png`, `rr-24.png`, `skf-1.png` trong `D:\Claude\TCVN-ISO\_khao-sat\` là file tạm – người dùng có thể xóa.

## 7. Đợt 3 – kiểm chứng dữ liệu và script (01/12/2026)

| Nội dung | Nguồn | Cách kiểm | Kết quả |
|---|---|---|---|
| Sai lệch cơ bản 500–3150 mm (A03 §6, 16 khoảng × d…u, D…U) | NĐT Bảng 1.5, 1.7 | **verify 11**: công thức ISO 286-1 (d = 16D^0,44 … u = IT7 + D) ±10 %; lỗ = −trục; K, k, h = 0 | 384 phép so, 0 sai. fit_lookup báo lỗi cho miền không quy định (a, b, c, K9 > 500 mm) |
| Dung sai hình học theo cấp 3–12 (B02, 4 nhóm, 56 hàng) | NĐT Bảng 2.7, 2.11, 2.15, 2.21 | **verify 12**: tỷ số cấp kề nhau theo dãy R5 (1,45–1,75), không giảm theo kích thước | 0 bất thường |
| Dung sai ren hệ mét (A09, 4 CSV) | NĐT Bảng 6.4–6.9 | **verify 13**: es(g), es(f) theo ISO 965-1 (±2 µm); EI = −es; hệ số cấp Td2/TD2 (lệch > 12,5 % = sai; 6–12,5 % = cảnh báo) + kiểm giới hạn M10-6H/6g, M12-6g, M8-7H bằng thread_tol.py | 557 phép so, 0 sai sau 22 hiệu chỉnh lỗi in NĐT (A09 §5); **6 ô ⚠️** lệch 1 bậc R40 để nguyên, ghi ở A09 §5 |
| Dung sai góc AT (A08, 13 khoảng L × cấp 5–12) | NĐT Bảng 5.6 | **verify 14**: dãy R10, ×1,6 mỗi cấp, ÷1,25 mỗi khoảng L (±3 %) | 0 sai (1 ô in 325 sửa 315). Góc côn tính lại từ độ côn – sửa 2 ô (côn 120°: nửa góc 60°; 1:6 = 9°31′38″) |
| Dung sai bánh răng (A10, 456 hàng) | NĐT Bảng 4.1–4.5, 7.29 | **verify 15**: W theo công thức so Bảng 7.29; giá trị không giảm theo cấp/dạng đối tiếp | 0 sai. ⚠️ Fr 190 (ngoài dãy) và 4 hàng Fr cấp 9 m > 10 để nguyên, ghi ở A10 |
| Script design_calc.py (E02–E08) | Shigley Ex.6-4, 7-1, 7-6, 10-4, 11-1, 11-3, 11-4, 14-4; Eq.7-40 | **verify 16**: 21 kết quả so đáp số sách | 0 sai (chênh ≤ 0,01 do làm tròn trong sách; Ex.11-3 chênh 0,1 % vì script dùng Eq.11-9 chính xác thay Eq.11-10 gần đúng) |
| Vật liệu (F01, 76 dòng) | Shigley A-20, A-21, A-24; MISUMI tr.625 | **verify 17**: Sy < Sut; đổi kpsi → MPa ×6,895 | 0 sai. Đối chiếu tay toàn bộ dòng A-21 với văn bản sách |
| Bu lông (E04) | Shigley Table 8-11, 8-15…8-17; MISUMI tr.616–617 (JIS B 1051) | Đọc văn bản; đối chiếu cấp 8.8 d ≤ 16 mm | Bổ sung trị số 8.8 d ≤ 16 mm từ JIS B 1051 (Shigley chỉ cho M16–M36) |
| Bảng hệ số AGMA, Kv, YN, ZN (E07) | Shigley Fig.14-14, 14-15, Table 14-2…14-10 | Đồ thị YN/ZN đọc lại ảnh trang 778 (110 dpi) vì OCR mất ký hiệu | Phương trình YN, ZN khớp hình gốc |
| Bảng nhóm mối hàn (E09) | Shigley Table 9-1, 9-2 | Đọc ảnh trang 499, 503, 504 (80 dpi) để mô tả hình dạng nhóm mối hàn | Dạng #7, #8 Table 9-2 ghi "xem hình gốc" – không suy theo tên |
| Độ vát đúc (E10) | Orlop Bảng 36, Hình 461 (tr.444) | Đọc ảnh trang 442 PDF (90 dpi); kiểm tg α với góc | ⚠️ ô h 200–800 mm in "3′" mâu thuẫn tg α = 0,010 (≈ 34′) – ghi cả hai |
| Nguyên tắc kết cấu (E10) | Orlop Tập 1 (OCR toàn bộ 604 trang, 200 dpi) | Trích ý theo đề mục; số trang in = trang PDF + 2 (kiểm ở tr.607, 444) | Chỉ trích ý, không trích nguyên văn |

**Kiểm cấu trúc**: 43 file references có frontmatter (id, title, trang_thai, tu_khoa); kiểm bảng Markdown: 0 lỗi (sửa 1 bảng ở E01 có ký tự `\|`). `python _sources/verify_all.py …` → **TỔNG SỐ Ô SAI: 0** (17 nhóm kiểm).

## 8. Hạn chế đã biết – Đợt 3
- F01 §6 (đối chiếu mác TCVN – AISI – JIS) là [KN]: bộ sưu tập không có tài liệu đối chiếu mác. Không có cơ tính mác TCVN theo tiêu chuẩn mác (chỉ có quy tắc ký hiệu).
- E07 chỉ theo AGMA; chưa có ISO 6336/TCVN; hệ số J phải đọc đồ thị Shigley Fig.14-6 (chưa số hóa).
- E08 chỉ lò xo nén; E09 trích ứng suất cho phép AISC (kết cấu xây dựng) – không thay quy phạm chuyên ngành.
- A09 còn 6 ô ⚠️ (lệch 1 bậc R40), A10 còn 1 ô ngoài dãy và 4 hàng Fr cấp 9 cần đối chiếu.
- Ảnh tạm Đợt 3 trong `D:\Claude\TCVN-ISO\_khao-sat\`: `sg778-0778.png`, `sg-0499.png`, `sg-0503.png`, `sg-0504.png`, `orl-442.png` (cùng các ảnh Đợt 2 `rr-23.png`, `rr-24.png`, `skf-1.png`) – người dùng có thể xóa.

## 9. Test tích hợp Inventor 2021 (01/12/2026)
Xem `bien-ban-test-inventor-2026-12-01.md`: thiết kế + mô hình hoàn thành, bản vẽ dừng ở bước hình cắt; 11 phát hiện (7 đã sửa trong skill, 4 thuộc MCP/template).

## 4. Cách chạy lại kiểm chứng
```
python tests/run_tests.py          # tự chứa
python _sources/verify_all.py <thư mục scripts của skill> <thư mục _khao-sat chứa shigley_A11-A14.txt, misumi_p11.txt, misumi_p13.txt, misumi_p15.txt, misumi_p16.txt, Dimensions_of_Holes_for_BULONG.txt>
```
Các file `_khao-sat` được trích từ PDF gốc trong `D:\Claude\TCVN-ISO\_khao-sat\`.
