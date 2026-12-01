---
id: B01
title: Dung sai hình dạng và vị trí bề mặt (GD&T) – ký hiệu, khung dung sai, chuẩn và cách chỉ dẫn trên bản vẽ
nhom: B – Hình học và nhám
tieu_chuan: TCVN 5906:1995 (tương đương ISO 1101:1983); TCVN 3384-93 (16 cấp chính xác hình dạng – vị trí); đối chiếu ASME Y14.5-2009
nguon:
  - "VK2: Vẽ kỹ thuật cơ khí T2 – Trần Hữu Quế, mục 7.2, Bảng 7-4, 7-5, hình 7-13…7-24, tr.17–23"
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn, Ch.2 mục 2.1–2.3, tr.75–83"
  - "SH: Shigley 10th ed., Ch.20 'Geometric Dimensioning and Tolerancing', tr.969–1010 (Bảng 20-1…20-3)"
phien_ban: 2026-12 (Đợt 1)
trang_thai: verified (ký hiệu, quy tắc ghi theo VK2); trị số dung sai theo cấp → B02 (Đợt 3)
tu_khoa: [dung sai hình dạng, dung sai vị trí, GD&T, độ thẳng, độ phẳng, độ tròn, độ trụ, song song, vuông góc, độ nghiêng, vị trí, đồng tâm, đối xứng, độ đảo, khung dung sai, chuẩn, datum, MMC, M, feature control frame]
---

# B01 – Dung sai hình dạng và vị trí bề mặt

## 1. Khái niệm [VK2 tr.17; NĐT tr.76–78]
- **Dung sai hình dạng**: giới hạn sai lệch của bề mặt (prôfin) thực so với bề mặt hình học lý tưởng mà kích thước trên bản vẽ xác định. Sai lệch hình dạng tính từ **bề mặt áp** (mặt phẳng áp, mặt trụ áp…) nằm phía ngoài vật liệu. **Nhám bề mặt không thuộc sai lệch hình dạng**. Sóng bề mặt có đặc tính của sai lệch hình dạng.
- **Dung sai vị trí**: giới hạn sai lệch vị trí thực của yếu tố (bề mặt, đường tâm, mặt phẳng đối xứng) so với vị trí danh nghĩa. Vị trí danh nghĩa xác định bởi kích thước danh nghĩa (thẳng hoặc góc) giữa yếu tố xét và **chuẩn**.
- **Chuẩn** có thể là mặt, đường sinh, điểm, đường tâm của mặt tròn xoay/ren, hoặc tổ hợp (đường tâm chung, mặt đối xứng chung) [NĐT tr.78, Bảng 2.3].
- Dung sai đồng tâm, đối xứng, giao trục có thể biểu thị **theo bán kính** hoặc **theo đường kính** (= 2 lần theo bán kính). Trên bản vẽ ISO/TCVN, ký hiệu Ø trước trị số nghĩa là miền theo đường kính [NĐT tr.78].
- **Dung sai không phụ thuộc** (không quan hệ): trị số cố định với mọi chi tiết. **Dung sai phụ thuộc** (quan hệ, ký hiệu Ⓜ): trị số thay đổi theo kích thước thực của yếu tố. Phần bổ sung Tb tính theo NĐT Bảng 2.4 [NĐT tr.78–79, 82].

## 2. Quy định chung (TCVN 5906:1995) [VK2 tr.17]
1. Dung sai hình dạng và vị trí được ghi bằng **ký hiệu** trên hình biểu diễn, hoặc bằng **lời văn** trong yêu cầu kỹ thuật.
2. Chỉ ghi ở **chỗ cần thiết** để đảm bảo chức năng và tính đổi lẫn.
3. **Khi chỉ ghi dung sai kích thước thì dung sai này đã bao hàm cả dung sai hình dạng và vị trí.** Nói cách khác, bề mặt không ghi dung sai hình dạng thì sai lệch hình dạng phải nằm trong miền dung sai kích thước [VK2 tr.17; NĐT tr.81–82].
4. Phạm vi dung sai hình dạng/vị trí khác phạm vi dung sai kích thước thì phải ghi riêng.
5. Được ghi dung sai hình dạng và vị trí ngay cả khi không ghi dung sai kích thước.
6. Chỉ dẫn không nhất thiết bao gồm phương pháp gia công, đo hay điều chỉnh.
7. Dung sai xác định một **miền** chứa yếu tố. Yếu tố có thể có hình dạng hay hướng bất kỳ trong miền đó, trừ khi có chú thích khác.
8. Dung sai áp dụng cho **toàn bộ chiều dài/bề mặt** của yếu tố, trừ khi có chỉ dẫn.
9. Yếu tố chuẩn phải đủ chính xác. Khi cần thì ghi dung sai hình dạng cho chính yếu tố chuẩn.

> ⚠️ **Lưu ý về nguyên tắc mặc định (tham khảo SH tr.982–983)**. Quy tắc 3 tương đương "nguyên tắc bao" (envelope principle, **Rule #1**) của ASME Y14.5: bề mặt yếu tố có kích thước không được vượt ra ngoài bao hình dạng lý tưởng ở trạng thái **MMC** (vật liệu lớn nhất). Hệ ISO hiện hành (ISO 8015) dùng nguyên tắc **độc lập** làm mặc định, và chỉ áp nguyên tắc bao khi ghi ký hiệu Ⓔ sau dung sai kích thước. Skill **theo TCVN 5906 và tài liệu nguồn**: dung sai kích thước bao hàm sai lệch hình dạng. Nếu mẫu HSTK của cơ quan ghi tham chiếu ISO 8015, phải ghi Ⓔ cho các mặt lắp ghép cần nguyên tắc bao. *(Nội dung về ISO 8015 là kiến thức chung, không có trong tài liệu nguồn – cần đối chiếu khi áp dụng.)*

## 3. Ký hiệu các dạng dung sai [VK2 Bảng 7-4; NĐT Bảng 2.1; SH Bảng 20-1]

| Nhóm | Đặc trưng | Ký hiệu | Cần chuẩn? | Tên tiếng Anh |
|---|---|---|---|---|
| **Dung sai hình dạng** | Độ thẳng | ⏤ | Không | Straightness |
| | Độ phẳng | ⏥ | Không | Flatness |
| | Độ tròn | ○ | Không | Circularity (Roundness) |
| | Độ trụ | ⌭ | Không | Cylindricity |
| | Prôfin của đường | ⌒ | Có thể | Profile of a line |
| | Prôfin của mặt | ⌓ | Có thể | Profile of a surface |
| **Dung sai hướng** | Độ song song | ∥ | **Có** | Parallelism |
| | Độ vuông góc | ⊥ | **Có** | Perpendicularity |
| | Độ nghiêng | ∠ | **Có** | Angularity |
| **Dung sai vị trí** | Vị trí | ⌖ | Thường có | Position |
| | Độ đồng tâm / đồng trục | ◎ | **Có** | Concentricity / Coaxiality |
| | Độ đối xứng | ⌯ | **Có** | Symmetry |
| **Dung sai độ đảo** | Độ đảo (hướng kính, mặt mút, theo hướng cho trước) | ↗ | **Có** | Circular runout |
| | Độ đảo toàn phần | ⌰ | **Có** | Total runout |

Phân nhóm theo VK2 Bảng 7-4. Cột "Cần chuẩn?" theo bản chất định nghĩa và SH Bảng 20-1. Ký hiệu Unicode dùng để soạn văn bản; trên bản vẽ dùng ký hiệu của phần mềm.

Ký hiệu bổ trợ [VK2 hình 7-24; SH Bảng 20-2, 20-3]:

| Ký hiệu | Ý nghĩa | Vị trí ghi |
|---|---|---|
| Ø | Miền dung sai hình trụ/tròn (trị số theo đường kính) | Trước trị số dung sai |
| SØ | Miền dung sai hình cầu | Trước trị số dung sai |
| Ⓜ | Nguyên tắc giới hạn lớn nhất của vật liệu (MMC / dung sai phụ thuộc) | Sau trị số dung sai; sau chữ chuẩn; hoặc cả hai |
| Ⓛ | Trạng thái vật liệu nhỏ nhất (LMC) | Như Ⓜ (SH Bảng 20-3) |
| Ⓟ | Miền dung sai nhô ra (projected) | Sau trị số (SH Bảng 20-3) |
| Ⓕ | Trạng thái tự do (chi tiết đàn hồi) | Sau trị số (SH Bảng 20-3) |
| [30] (số trong khung) | Kích thước lý thuyết đúng (basic dimension) – kích thước định vị danh nghĩa của dung sai vị trí/prôfin/nghiêng, **không có dung sai riêng** | Trên đường kích thước (VK2 Bảng 7-5 ví dụ 8, 11) |

**Trạng thái vật liệu** [SH tr.982]: **MMC** của trục là khi đường kính **lớn nhất** (dmax); MMC của lỗ là khi đường kính **nhỏ nhất** (Dmin). LMC thì ngược lại.

## 4. Khung dung sai (khung chữ nhật) [VK2 tr.18, hình 7-13]
Khung chia 2 hoặc nhiều ô, ghi **từ trái sang phải**:
1. **Ô 1** – ký hiệu dạng dung sai (mục 3).
2. **Ô 2** – trị số dung sai **tổng cộng**, cùng đơn vị với kích thước thẳng (mm). Thêm **Ø** trước trị số nếu miền dung sai tròn/trụ; thêm **"cầu Ø" (SØ)** nếu miền là cầu.
3. **Ô 3 (và các ô sau)** – chữ hoa ký hiệu chuẩn, khi cần.

Ví dụ: `[⏤ │ 0,1]` (độ thẳng 0,1) ; `[∥ │ 0,1 │ A]` (độ song song 0,1 so với chuẩn A).

## 5. Đường dẫn – chỉ vào yếu tố được ghi dung sai [VK2 tr.18–19, hình 7-14…7-16]
Khung nối với yếu tố bằng **đường dẫn nét liền mảnh, đầu có mũi tên**, chỉ vào:
- **Đường bao của yếu tố hoặc đường kéo dài của nó (không phải đường kích thước)** → dung sai thuộc về **đường hay mặt** đó (H.7-14).
- **Đường kích thước kéo dài (thẳng hàng với đường kích thước) của đường kính** → dung sai thuộc về **đường trục hay mặt phẳng đối xứng** của yếu tố được ghi kích thước (H.7-15).
- **Đường trục** → dung sai thuộc **đường trục hay mặt đối xứng chung của nhiều yếu tố** (H.7-16).

> Quy tắc then chốt khi vẽ: mũi tên **lệch khỏi** đường kích thước thì dung sai thuộc **bề mặt**. Mũi tên **thẳng hàng** đường kích thước thì dung sai thuộc **đường tâm / mặt đối xứng**.

## 6. Ký hiệu chuẩn [VK2 tr.19–20, hình 7-17…7-21]
- Nối khung với yếu tố chuẩn bằng đường dẫn nét liền mảnh, **cuối là tam giác tô đen** đặt tại:
  - đường bao hoặc đường kéo dài (không phải đường kích thước) → chuẩn là **đường hay mặt** (H.7-17);
  - đường kích thước kéo dài của đường kính → chuẩn là **đường trục hay mặt đối xứng** của chi tiết đó (H.7-18);
  - đường trục hay mặt đối xứng chung của nhiều yếu tố, khi đường trục đó xác định đủ chính xác (H.7-19).
- Khung không nối trực tiếp được với yếu tố chuẩn thì dùng **chữ hoa đóng khung** gắn tam giác đen trên yếu tố chuẩn và ghi cùng chữ đó vào ô chuẩn của khung dung sai. Các chuẩn khác nhau dùng chữ khác nhau (H.7-20).
- **Hai yếu tố có vai trò như nhau** thì không cần chỉ định chuẩn (H.7-21).

## 7. Dung sai trên chiều dài xác định, Ⓜ [VK2 tr.20, hình 7-22…7-24]
- Dung sai cho **một độ dài xác định**: ghi độ dài sau trị số, cách nhau dấu gạch nghiêng: `[∥ │ 0,01/100 │ B]`.
- Kết hợp **toàn bộ chiều dài + chiều dài giới hạn** (cùng loại, trị số nhỏ hơn): ghi trị số trên chiều dài giới hạn **dưới** trị số toàn bộ trong cùng ô: `[∥ │ 0,1 / 0,05/100]` (0,1 trên toàn bộ; 0,05 trên mỗi 100 mm).
- Trên diện tích xác định: `[⏥ │ 0,1/100×100]`.
- **Nguyên tắc giới hạn lớn nhất của vật liệu Ⓜ** ghi sau: trị số dung sai `[◎ │ Ø0,04Ⓜ │ A]`; sau chữ chuẩn `[◎ │ Ø0,04 │ AⓂ]`; hoặc cả hai `[◎ │ Ø0,04Ⓜ │ AⓂ]`.

## 8. Ví dụ chỉ dẫn (diễn giải VK2 Bảng 7-5, tr.20–23)
| # | Dạng | Ghi trên bản vẽ | Ý nghĩa |
|---|---|---|---|
| 1 | Độ thẳng | `[⏤ │ 0,01]` chỉ vào đường sinh mặt côn | Độ thẳng đường sinh mặt côn 0,01 mm |
| 1b | Độ thẳng | `[⏤ │ 0,25 / 0,1/100]` | 0,25 mm trên toàn chiều dài và 0,1 mm trên mỗi 100 mm |
| 2 | Độ phẳng | `[⏥ │ 0,1]` ; `[⏥ │ 0,1/100×100]` | Độ phẳng 0,1 mm; 0,1 mm trên diện tích 100×100 mm |
| 3 | Độ tròn | `[○ │ 0,02]` | Độ tròn mặt trụ (hoặc mặt côn) 0,02 mm |
| 4 | Độ trụ | `[⌭ │ 0,04]` ; `[⌭ │ 0,01/50]` kèm `[○ │ 0,004]` | Độ trụ 0,04 mm; độ trụ 0,01 mm trên 50 mm, độ tròn 0,004 mm |
| 5 | Prôfin của đường | `[⌒ │ 0,04]` | Prôfin nằm giữa hai đường bao các vòng tròn Ø0,04 mm có tâm trên prôfin lý thuyết |
| 6 | Độ song song | `[∥ │ 0,02 │ A]` | Song song của mặt so với mặt A: 0,02 mm |
| 7 | Độ vuông góc | `[⊥ │ 0,02 │ A]` ; `[⊥ │ 0,06 │ A]` | Vuông góc mặt so với mặt A 0,02 mm; vuông góc đường tâm lỗ so với đường tâm lỗ A 0,06 mm |
| 8 | Độ nghiêng | `[∠ │ 0,08 │ A]` + góc lý thuyết [60°] | Độ nghiêng đường tâm lỗ so với mặt A: 0,08 mm |
| 9 | Độ đồng tâm | `[◎ │ Ø0,08 │ …]` | Đồng tâm của lỗ so với lỗ chuẩn: Ø0,08 mm |
| 10 | Độ đối xứng | `[⌯ │ 0,05 │ A]` | Đối xứng rãnh chữ T 0,05 mm, chuẩn là mặt đối xứng A |
| 11 | Vị trí | `[⌖ │ Ø0,06]` + kích thước lý thuyết đóng khung | Vị trí đường tâm lỗ: Ø0,06 mm |
| 12 | Độ đảo theo hướng cho trước | `[↗ │ 0,1 │ C]` | Đảo theo hướng mũi tên của mặt côn so với trục mặt C: 0,1 mm |
| 13 | Độ đảo hướng kính | `[↗ │ 0,01 │ A]` | Đảo hướng kính của trục so với đường tâm mặt côn: 0,01 mm |
| 14 | Độ đảo mặt mút (hướng trục) | `[↗ │ 0,1/Ø20 │ A]` | Đảo mặt mút trên đường kính 20 mm so với trục A: 0,1 mm |
| 15 | Độ đảo toàn phần hướng kính | `[⌰ │ 0,1 │ A]` | Mặt nằm giữa hai mặt trụ đồng trục với chuẩn A, cách nhau 0,1 mm |

## 9. Hướng dẫn chọn và ghi cho skill (kết hợp nguồn)
- **Chỉ ghi khi chức năng đòi hỏi** (quy tắc 2.2). Mặt không ghi thì hình dạng nằm trong dung sai kích thước. Hướng và vị trí không ghi thì dùng dung sai hình học chung (A05, ISO 2768-2).
- **Trị số dung sai hình dạng nhỏ hơn dung sai kích thước** của chính bề mặt đó [NĐT tr.81–82]. Theo NĐT, độ phẳng/độ thẳng được quy định theo 3 mức độ chính xác hình học tương đối: **thường, cao, rất cao ≈ 60 %, 40 %, 25 % dung sai kích thước** [NĐT tr.81]. Bảng trị số đầy đủ theo 16 cấp (TCVN 3384-93) → B02 (Đợt 3).
- Với mối ghép có L/d = 2…5, dung sai hình dạng lấy thô hơn 1 cấp. L/d > 5 thì thô hơn 2 cấp so với trường hợp thường (L/d < 2) [NĐT tr.82].
- Gợi ý chuẩn điển hình **[KN]**: trục bậc thì chuẩn là đường tâm chung hai ngõng lắp ổ (A–B), ghi ↗ cho các mặt lắp bánh răng/vai trục. Thân hộp thì chuẩn là mặt đáy lắp ghép (A) và lỗ ổ chính (B), ghi ∥/⊥ cho các lỗ ổ khác.
- Lắp ổ lăn: dung sai độ trụ, độ đảo vai trục theo cấp chính xác ổ → A06/Đợt 2 (NĐT Ch.3 mục 3.3).

## 10. Áp dụng trong phần mềm
- **Inventor 2021 (bản vẽ)**: *Annotate → Feature Control Frame* (chọn ký hiệu, trị số, chuẩn, Ⓜ…). *Datum Identifier Symbol* cho chuẩn (tam giác đen). Gắn mũi tên lên **cạnh/đường gióng** khi dung sai thuộc bề mặt. Gắn lên **kích thước** (*attach to dimension*) khi thuộc đường tâm. Style: *Feature Control Frame Style* theo ISO.
- **SolidWorks 2024**: *Annotation → Geometric Tolerance* và *Datum Feature*. Gắn vào kích thước khi dung sai thuộc đường tâm. *DimXpert* có thể tự sinh FCF nhưng phải kiểm tra theo quy tắc mục 5, 6.
- Ký hiệu chuẩn của phần mềm hệ ASME có thể là tam giác rỗng → đặt Drafting Standard **ISO** để ra tam giác tô đen như TCVN.
