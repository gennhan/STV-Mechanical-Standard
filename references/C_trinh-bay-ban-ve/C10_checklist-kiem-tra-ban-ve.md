---
id: C10
title: Checklist kiểm tra bản vẽ chi tiết và bản vẽ lắp trước khi xuất (HSTK)
nhom: C – Trình bày bản vẽ
tieu_chuan: Tổng hợp từ A01–A07, B01, B03, C01–C09 của skill
nguon:
  - "Các file tham chiếu trong cột 'File' của từng mục"
phien_ban: 2026-12 (Đợt 1, bổ sung mục H, I ở Đợt 2)
trang_thai: verified (mỗi mục dẫn về file nguồn)
tu_khoa: [checklist, kiểm tra bản vẽ, soát bản vẽ, bản vẽ lắp, bảng kê, số vị trí, ren, then, hàn, trước khi in, HSTK, lỗi thường gặp]
---

# C10 – Checklist kiểm tra bản vẽ chi tiết và bản vẽ lắp

**Cách dùng cho skill**: sau khi tạo/xuất bản vẽ 2D từ Inventor hoặc SolidWorks, rà **từng mục**. Ghi kết quả **Đạt / Không đạt / Không áp dụng**. Mục "Không đạt" phải sửa hoặc báo người dùng. Mức độ: **[!]** lỗi nghiêm trọng (sai kỹ thuật, có thể làm hỏng chi tiết); [ ] lỗi trình bày.

## A. Khổ giấy, khung, khung tên (C01, C02)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| A1 | Khổ giấy đúng dãy A, là khổ nhỏ nhất đủ rõ. A4 đặt đứng, A3–A0 đặt ngang | [ ] | C01 §1, §3 |
| A2 | Template đúng mẫu HSTK cơ quan (lề, khung tên, kích thước ô) | [ ] | C01 §2, §4 |
| A3 | Khung tên đủ: tên, ký hiệu bản vẽ, vật liệu, tỉ lệ, khối lượng, tờ/số tờ, người lập/kiểm/duyệt, ngày | [ ] | C01 §4 |
| A4 | Dữ liệu khung tên **liên kết tự động** với thuộc tính mô hình (không gõ tay lệch với mô hình) | **[!]** | C01 §7 |
| A5 | Tỉ lệ thuộc dãy chuẩn. Tỉ lệ phụ ghi cạnh tên hình | [ ] | C02 §1 |
| A6 | Hai bề rộng nét đậm/mảnh tỉ lệ 2:1 (nhóm 0,5 hoặc 0,7). Chữ số kích thước ≥ 2,5 mm, chữ tiếng Việt hiển thị đủ dấu | [ ] | C02 §2–3 |

## B. Hình biểu diễn (C03)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| B1 | **Phương pháp chiếu = GÓC CHIẾU THỨ NHẤT**: hình chiếu bằng nằm **dưới**, hình chiếu từ trái nằm **bên phải** hình chiếu đứng | **[!]** | C03 §1 |
| B2 | Hình chiếu chính thể hiện đặc trưng, theo vị trí làm việc/gia công. Trục, bạc đặt nằm ngang | [ ] | C03 §2 |
| B3 | Số hình tối thiểu nhưng đủ. Không còn phần tử nào chưa xác định được hình dạng | **[!]** | C03 §2 |
| B4 | Hình cắt có vết cắt, mũi tên, chữ (A–A) đúng quy tắc, trừ trường hợp được miễn | [ ] | C03 §4.4 |
| B5 | Trục, bu lông, chốt, then, gân, nan hoa **không cắt dọc** | [ ] | C03 §4.5 |
| B6 | Gạch mặt cắt 45°, cùng chi tiết cùng kiểu, chi tiết kề nhau khác kiểu. Không gạch qua chữ số | [ ] | C03 §5 |
| B7 | Nửa hình chiếu/nửa hình cắt: phần cắt bên phải trục, phân cách bằng trục (hoặc lượn sóng khi có nét đậm trùng trục) | [ ] | C03 §4.3 |
| B8 | Hình trích có vòng tròn + chữ, nhãn dạng `A (5:1)` | [ ] | C03 §7 |
| B9 | Không còn **tangent edges** liền đậm. Giao tuyến tưởng tượng nét mảnh, không chạm đường bao. Tâm đường tròn là giao hai gạch | [ ] | C02 §2.3, C03 §8 |
| B10 | Nét khuất chỉ để lại khi cần thiết cho việc hiểu hình | [ ] | C03 §4.3 |

## C. Kích thước (C04, A01, A05)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| C1 | **Đủ** kích thước để chế tạo và kiểm tra (định hình, định vị, định khối). Mỗi chiều có chuẩn rõ | **[!]** | C04 §1, §5 |
| C2 | **Không thừa, không lặp, không tạo chuỗi khép kín**. Kích thước tham khảo trong ngoặc | **[!]** | C04 §1, §6 |
| C3 | Kích thước danh nghĩa thuộc dãy ưu tiên Ra (khi tự thiết kế) | [ ] | A01 §7 |
| C4 | Ký hiệu đúng: Ø, R, □, cầu/SØ, độ côn (đỉnh hướng về đỉnh côn), độ dốc | [ ] | C04 §4 |
| C5 | Chữ số đặt trên đường kích thước, đúng hướng, không bị nét cắt. Mũi tên kín 30° | [ ] | C04 §2–3 |
| C6 | Kích thước không đúng tỉ lệ (ghi đè, break) có **gạch dưới** | [ ] | C04 §3, §9 |
| C7 | Phần tử lặp ghi số lượng (`6×Ø10`, `5×20=100`). Mép vát ghi `C×45°` | [ ] | C04 §7 |
| C8 | Chiều sâu lỗ khoan không tính phần côn 120°. Lỗ ren ghi đủ ren và chiều sâu | [ ] | C04 §7 |

## D. Dung sai, lắp ghép (A01–A05)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| D1 | Mọi **kích thước chức năng/lắp ghép** có miền dung sai hoặc sai lệch | **[!]** | A01 §6, C04 §5 |
| D2 | **Trị số sai lệch đúng** (đối chiếu `fit_lookup.py`). Chú ý kích thước nằm đúng biên khoảng, M6 khoảng 250–315 | **[!]** | A02, A03 |
| D3 | Hai sai lệch cùng số chữ số thập phân. Sai lệch 0 ghi "0". Đối xứng ghi ± | [ ] | A01 §6.1–6.2 |
| D4 | Bản vẽ chi tiết **chỉ ghi miền của chính chi tiết** (không ghi H7/g6) | [ ] | A01 §6.2, §10 |
| D5 | Lắp ghép chọn trong **danh sách ưu tiên**. Hệ lỗ là mặc định. Lắp ổ lăn theo A06 (không theo bảng chung) | [ ] | A04 §1–2 |
| D6 | Có câu **dung sai chung** (một cách duy nhất) trong yêu cầu kỹ thuật/khung tên | **[!]** | A05 §1, §5 |
| D7 | Dấu thập phân là **dấu phẩy** | [ ] | A01 §6.1 |

## E. Dung sai hình học (B01)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| E1 | Chỉ ghi ở chỗ chức năng cần. Trị số dung sai hình dạng < dung sai kích thước của mặt đó | [ ] | B01 §2, §9 |
| E2 | Khung dung sai đúng thứ tự: ký hiệu – trị số (Ø nếu miền tròn) – chuẩn | **[!]** | B01 §4 |
| E3 | Mũi tên chỉ vào **bề mặt** (lệch khỏi đường kích thước) hay **đường tâm** (thẳng hàng đường kích thước) đúng ý đồ | **[!]** | B01 §5 |
| E4 | Mọi dung sai hướng/vị trí/độ đảo đều có **chuẩn** và chuẩn được ký hiệu trên hình (tam giác đen + chữ) | **[!]** | B01 §3, §6 |
| E5 | Kích thước định vị của dung sai vị trí là **kích thước lý thuyết** (đóng khung) | [ ] | B01 §3 |

## F. Nhám, xử lý bề mặt (B03)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| F1 | Mỗi bề mặt có độ nhám xác định (trực tiếp hoặc ký hiệu chung góc trên phải + `(√)`) | **[!]** | B03 §5 |
| F2 | Ký hiệu đúng loại: √ / √ gạch ngang (có tách phoi) / √ vòng tròn (không tách phoi, giữ nguyên) | [ ] | B03 §4 |
| F3 | Trị số Ra thuộc dãy ưu tiên, phù hợp cấp IT và phương pháp gia công | [ ] | B03 §2, §7–8 |
| F4 | Đỉnh ký hiệu chạm bề mặt từ ngoài vật liệu. Mỗi bề mặt ghi một lần | [ ] | B03 §5 |
| F5 | Nhiệt luyện/lớp phủ ghi cơ tính và chiều sâu trong khoảng giới hạn (HRC…, h…) | **[!]** | B03 §6 |

## G. Yêu cầu kỹ thuật, vật liệu, kết cấu (C08)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| G1 | Có mục yêu cầu kỹ thuật phía trên khung tên, đánh số, câu ngắn có trị số | [ ] | C08 §4 |
| G2 | Vật liệu ghi đúng ký hiệu (TCVN hoặc theo mẫu cơ quan), trùng vật liệu trong mô hình | **[!]** | C08 §5 |
| G3 | Thể hiện đủ góc lượn, mép vát, rãnh thoát dao, độ nghiêng thoát khuôn, hoặc có câu ghi chung | [ ] | C08 §6 |
| G4 | Ký hiệu bản vẽ trùng mã chi tiết trong BOM/bảng kê | **[!]** | C08 §8 |

## H. Biểu diễn quy ước chi tiết tiêu chuẩn và mối ghép (C05–C07)
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| H1 | Ren: đỉnh nét đậm, chân nét mảnh; mặt đầu có 3/4 vòng mảnh, không vẽ vòng mép vát; gạch mặt cắt đến đường đỉnh | **[!]** | C05 §3 |
| H2 | Ký hiệu ren đúng thứ tự (M, d, ×P bước nhỏ, LH, -miền dung sai); không ghi bước thô; lỗ ren có chiều dài ren (và chiều sâu lỗ khi khác 1,25×) | **[!]** | C05 §4 |
| H3 | Rãnh then ghi d − t1 / d + t2 (hoặc t1, t2) với sai lệch; then, chốt, bu lông không bị cắt dọc | [ ] | A07 §1, C06 §1 |
| H4 | Then hoa / bánh răng / đĩa xích: mặt chia chấm gạch mảnh; răng không gạch mặt cắt; có ký hiệu then hoa hoặc bảng thông số bánh răng góc trên phải | **[!]** | C06 §2, C07 §2 |
| H5 | Ký hiệu hàn theo ISO 2553 (nét liền + nét đứt nhận dạng, a/z trước trị số, chu vi/công trường nếu có) | [ ] | C06 §5 |
| H6 | Lò xo: có biểu đồ lực, số vòng làm việc, toàn bộ, hướng xoắn, vòng giữa thay bằng chấm gạch | [ ] | C07 §4 |
| H7 | Chi tiết mua (ổ lăn, phớt) vẽ đơn giản hóa đúng ISO 8826/9222; ghi ký hiệu trong bảng kê | [ ] | C07 §5–6 |

## I. Bản vẽ lắp (C09) – chỉ áp dụng cho bản vẽ lắp
| # | Mục kiểm tra | Mức | File |
|---|---|---|---|
| I1 | Đủ 5 nội dung: hình biểu diễn, kích thước, chỉ dẫn liên kết, số vị trí, khung tên + bảng kê | **[!]** | C09 §1 |
| I2 | Chỉ ghi kích thước quy cách, lắp ráp (có ký hiệu lắp ghép), đặt máy, choán chỗ, giới hạn | [ ] | C09 §4 |
| I3 | Mọi chi tiết có số vị trí; số vị trí trên giá ngang, thẳng hàng/cột, ngoài hình, khổ chữ lớn hơn chữ số kích thước; đường dẫn không cắt nhau | **[!]** | C09 §5 |
| I4 | Số vị trí khớp 1–1 với bảng kê; bảng kê đúng thứ tự phần, sản phẩm tiêu chuẩn ghi đủ ký hiệu tiêu chuẩn | **[!]** | C09 §6 |
| I5 | Quy ước TCVN 3826: mặt tiếp xúc một nét, khe hở lắp không vẽ (trừ khi phóng đại có chủ ý), chi tiết kề nhau gạch khác hướng, chi tiết bị lược có ghi chú | [ ] | C09 §3 |
| I6 | Có yêu cầu kỹ thuật lắp: điều chỉnh, gia công khi lắp (lỗ chốt), bôi trơn, chạy thử, đặc tính | [ ] | C09 §8 |

## Kết quả
- Có bất kỳ mục **[!]** "Không đạt" → **không xuất** HSTK, báo người dùng.
- Ghi tóm tắt: số mục Đạt / Không đạt / Không áp dụng, kèm danh sách sửa.
