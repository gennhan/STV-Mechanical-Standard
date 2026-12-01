---
id: A08
title: Dung sai kích thước góc và côn – dãy góc danh nghĩa, độ nghiêng, độ côn tiêu chuẩn (kể cả côn Morse, 7:24), cấp chính xác góc AT, lắp ghép côn trơn, cách ghi trên bản vẽ
nhom: A – Dung sai lắp ghép
tieu_chuan: TCVN 259-86 (góc danh nghĩa, độ côn ≈ ISO 1119), TCVN 260-86 (dung sai góc ≈ ISO 1947), lắp ghép côn (≈ ISO 5166) [KN]; ghi côn trên bản vẽ ISO 3040 [KN]
nguon:
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn, Ch.5: Bảng 5.1 (tr.158), 5.2, 5.3 (tr.159), 5.4 (tr.160–161), 5.5 (tr.162–163), 5.6 (tr.165–166), mục 5.2 lắp ghép côn trơn (tr.167–171) – đọc ảnh 150–200 dpi"
  - "Kiểm chứng: góc côn tính lại α = 2·arctg(1/(2C)); dung sai AT theo quy luật dãy R10 (mỗi cấp × 1,6; mỗi khoảng L ÷ 1,25)"
  - "Dữ liệu máy đọc: data/angle_tol_AT.csv"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
du_lieu_may: [data/angle_tol_AT.csv]
tu_khoa: [dung sai góc, AT, ATα, ATh, ATD, độ côn, góc côn, độ nghiêng, côn Morse, côn 7:24, côn 1:10, côn 1:50, lắp ghép côn, mặt phẳng chuẩn, khoảng cách chuẩn, TCVN 259, TCVN 260, ISO 1947, ISO 1119]
---

# A08 – Dung sai góc và côn

## 1. Định nghĩa [NĐT tr.157–158, 164]
- **Độ côn** C = (D − d)/L = 2·tg(α/2). Ghi dạng `1:C` (ví dụ 1:10). **Góc côn α** = góc giữa hai đường sinh; **góc nghiêng** α/2.
- **Độ nghiêng** S = tg β (lăng trụ, mặt phẳng nghiêng). Ghi dạng `∠1:50` (ký hiệu độ dốc, C04).
- **Dung sai góc AT** = αmax − αmin, biểu thị bằng:
  - **ATα** (µrad) hoặc **AT′α** (độ, phút, giây làm tròn);
  - **ATh** (µm) = khoảng lệch vuông góc với một cạnh tại khoảng cách L1 từ đỉnh: **ATh = ATα · L1 · 10⁻³** (ATα µrad, L1 mm);
  - **ATD** (côn): dung sai hiệu đường kính hai mặt cắt cách nhau L. Côn **C ≤ 1:3**: ATD ≈ ATh (theo L). Côn **C > 1:3**: tra theo chiều dài đường sinh L1, ATD = ATh / cos(α/2).
- TCVN 260-86 có **17 cấp** (AT1…AT17, cấp 1 chính xác nhất). NĐT chỉ in **cấp 5 … 12**. Ghi: `AT7`.
- Miền dung sai góc có thể **một phía** (+AT hoặc −AT) hoặc **đối xứng** (±AT/2) quanh góc danh nghĩa (NĐT hình 5-7).

## 2. Dãy góc danh nghĩa (TCVN 259-86, NĐT Bảng 5.2) – ưu tiên dãy 1
| Dãy 1 | Dãy 2 | Dãy 3 |
|---|---|---|
| 0°; 5°; 15°; 20°; 30°; 45°; 60°; 90°; 120° | 30′; 1°; 2°; 3°; 4°; 6°; 7°; 8°; 10°; 40°; 75° | 15′; 45′; 1°30′; 2°30′; 9°; 12°; 18°; 22°; 25°; 35°; 50°; 55°; 65°; 70°; 80°; 85°; 100°; 110°; 135°; 150°; 165°; 180°; 270°; 360° |

**Độ nghiêng tiêu chuẩn** (NĐT Bảng 5.3): 1:500 (6′52,5″); 1:200 (17′11,3″); 1:100 (34′22,6″); 1:50 (1°08′44,7″); 1:20 (2°51′44,7″); 1:10 (5°42′38,1″).

## 3. Độ côn tiêu chuẩn (NĐT Bảng 5.4, 5.5) – góc tính lại bằng α = 2·arctg(1/2C)
### 3.1 Côn thông dụng
| Độ côn | Góc côn α | α (rad) | Góc nghiêng α/2 | Ví dụ áp dụng (NĐT) |
|---|---|---|---|---|
| 1:200 | 0°17′11,3″ | 0,005000 | 0°08′35,7″ | Bu lông côn cố định, trục tâm côn |
| 1:100 | 0°34′22,6″ | 0,010000 | 0°17′11,3″ | Then vát, trục tâm côn |
| **1:50** | 1°08′45,2″ | 0,019999 | 0°34′22,6″ | **Chốt côn**, chốt định vị, đầu trục lắp tay quay, then vát |
| 1:30 | 1°54′34,9″ | 0,033330 | 0°57′17,4″ | Ngõng côn trục chính máy công cụ; côn lắp dao doa, dao khoét |
| 1:20 | 2°51′51,1″ | 0,049990 | 1°25′55,5″ | Côn hệ mét dụng cụ; lỗ côn trục chính |
| 1:15 | 3°49′05,9″ | 0,066642 | 1°54′32,9″ | Mối nối côn chịu lực dọc trục; pittông – cán pittông |
| 1:12 | 4°46′18,8″ | 0,083285 | 2°23′09,4″ | Bạc côn cố định ổ bi, ổ đũa (ổ lỗ côn) |
| **1:10** | 5°43′29,3″ | 0,099917 | 2°51′44,7″ | **Đầu trục động cơ, khớp nối trục**, bạc điều chỉnh ổ trục chính |
| 1:8 | 7°09′09,6″ | 0,124838 | 3°34′34,8″ | Trục lắp cam |
| 1:7 | 8°10′16,4″ | 0,142615 | 4°05′08,2″ | Van nút, đầu trục chính máy mài |
| 1:5 | 11°25′16,3″ | 0,199337 | 5°42′38,1″ | Mối nối dễ tháo chịu lực hướng kính; ly hợp côn ma sát |
| 1:3 | 18°55′28,7″ | 0,330297 | 9°27′44,4″ | Khớp nối có mômen giới hạn |
| 1:1,866 | 30° | 0,523599 | 15° | Khớp nối ma sát, chấu kẹp |
| 1:1,207 | 45° | 0,785398 | 22°30′ | Đầu đinh tán chìm d 27–36; côn làm kín ống nối ren |
| 1:0,866 | **60°** | 1,047198 | 30° | **Mũi tâm, lỗ tâm**, đầu đinh tán chìm d 16–24 |
| 1:0,652 | 75° | 1,308997 | 37°30′ | Đầu vít chìm, mũi tâm dụng cụ |
| 1:0,5 | **90°** | 1,570796 | 45° | **Đầu vít chìm**, mặt vát trục, côn van – xu páp |
| 1:0,289 | **120°** | 2,094395 | **60°** | Mặt vát trong lỗ, mặt vát đai ốc, đầu vít; **đáy lỗ khoan (vẽ)** |

⚠️ NĐT in góc nghiêng của côn 120° là "30°" (radian 1,047198 = 60°) → dùng **60°**. Góc tính lại khác NĐT ≤ 0,2″ do quy tròn (1:200, 1:30, 1:10).

### 3.2 Côn công dụng đặc biệt
| Côn | Độ côn | Góc côn α | α (rad) | Ghi chú |
|---|---|---|---|---|
| **Morse số 0** | 1:19,212 | 2°58′54″ | 0,052039 | Đường kính 9,045 mm |
| **Morse số 1** | 1:20,047 | 2°51′27″ | 0,049872 | 12,065 mm |
| **Morse số 2** | 1:20,020 | 2°51′41″ | 0,049940 | 17,780 mm |
| **Morse số 3** | 1:19,922 | 2°52′31″ | 0,050185 | 23,825 mm |
| **Morse số 4** | 1:19,254 | 2°58′30″ | 0,051926 | 31,267 mm |
| **Morse số 5** | 1:19,002 | 3°00′52″ | 0,052614 | 44,399 mm |
| **Morse số 6** | 1:19,180 | 2°59′12″ | 0,052126 | 63,348 mm |
| **7:24** | 1:3,429 | 16°35′39″ | 0,289625 | **Đầu trục chính máy phay** (côn ISO/SK), bạc chuyển tiếp |
| 1:16 | 1:16 | 3°34′47″ | 0,062480 | Ren ống côn công dụng chung (R, Rc), côn dụng cụ Mỹ |
| 1:24 | 1:24 | 2°23′13″ | 0,041661 | Côn dụng cụ Mỹ nhỏ hơn Morse 1 |
| 1:32 | 1:32 | 1°47′25″ | 0,031247 | Ren côn ống nối |
| 7:64 | 1:9,143 | 6°15′38″ | 0,109266 | Lỗ lắp trục tâm bàn máy xọc răng |
| 3:25 | 1:8,333 | 6°52′02″ | 0,119856 | Ren miệng bình khí, van bình ôxy |
| 1:6 | 1:6 | 9°31′38″ | 0,166282 | Ren khóa ống |
| 1:4 | 1:4 | 14°15′00″ | 0,248710 | Đầu bích trục chính, mâm cặp |
| 1:1,5 | 1:1,5 | 36°52′12″ | 0,643501 | Nối ren ống nặng có đệm côn |

Đường kính Morse là đường kính cơ sở (NĐT Bảng 5.5). Kích thước đầy đủ của chuôi/lỗ Morse không có trong nguồn → dùng thư viện phần mềm hoặc catalog dụng cụ. ⚠️ NĐT ghi 1:6 là 9°31′33″; tính lại 9°31′38″.

## 4. Trị số dung sai góc ATα (µrad và giá trị góc tương ứng) – NĐT Bảng 5.6
L = chiều dài cạnh ngắn của góc (L1) hoặc chiều dài côn (côn C ≤ 1:3). **Cấp 5…12**:

| L (mm) | AT5 | AT6 | AT7 | AT8 | AT9 | AT10 | AT11 | AT12 |
|---|---|---|---|---|---|---|---|---|
| đến 10 | 315 µrad (1′05″) | 500 µrad (1′43″) | 800 µrad (2′45″) | 1250 µrad (4′18″) | 2000 µrad (6′53″) | 3150 µrad (10′50″) | 5000 µrad (17′11″) | 8000 µrad (27′30″) |
| > 10 – 16 | 250 µrad (52″) | 400 µrad (1′23″) | 630 µrad (2′10″) | 1000 µrad (3′26″) | 1600 µrad (5′30″) | 2500 µrad (8′36″) | 4000 µrad (13′45″) | 6300 µrad (21′39″) |
| > 16 – 25 | 200 µrad (41″) | 315 µrad (1′05″) | 500 µrad (1′43″) | 800 µrad (2′45″) | 1250 µrad (4′18″) | 2000 µrad (6′53″) | 3150 µrad (10′50″) | 5000 µrad (17′11″) |
| > 25 – 40 | 160 µrad (33″) | 250 µrad (52″) | 400 µrad (1′23″) | 630 µrad (2′10″) | 1000 µrad (3′26″) | 1600 µrad (5′30″) | 2500 µrad (8′36″) | 4000 µrad (13′45″) |
| > 40 – 63 | 125 µrad (26″) | 200 µrad (41″) | 315 µrad (1′05″) | 500 µrad (1′43″) | 800 µrad (2′45″) | 1250 µrad (4′18″) | 2000 µrad (6′53″) | 3150 µrad (10′50″) |
| > 63 – 100 | 100 µrad (21″) | 160 µrad (33″) | 250 µrad (52″) | 400 µrad (1′23″) | 630 µrad (2′10″) | 1000 µrad (3′26″) | 1600 µrad (5′30″) | 2500 µrad (8′36″) |
| > 100 – 160 | 80 µrad (17″) | 125 µrad (26″) | 200 µrad (41″) | 315 µrad (1′05″) | 500 µrad (1′43″) | 800 µrad (2′45″) | 1250 µrad (4′18″) | 2000 µrad (6′53″) |
| > 160 – 250 | 63 µrad (13″) | 100 µrad (21″) | 160 µrad (33″) | 250 µrad (52″) | 400 µrad (1′23″) | 630 µrad (2′10″) | 1000 µrad (3′26″) | 1600 µrad (5′30″) |
| > 250 – 400 | 50 µrad (10″) | 80 µrad (17″) | 125 µrad (26″) | 200 µrad (41″) | 315 µrad (1′05″) | 500 µrad (1′43″) | 800 µrad (2′45″) | 1250 µrad (4′18″) |
| > 400 – 630 | 40 µrad (8″) | 63 µrad (13″) | 100 µrad (21″) | 160 µrad (33″) | 250 µrad (52″) | 400 µrad (1′23″) | 630 µrad (2′10″) | 1000 µrad (3′26″) |
| > 630 – 1000 | 31,5 µrad (6″) | 50 µrad (10″) | 80 µrad (17″) | 125 µrad (26″) | 200 µrad (41″) | 315 µrad (1′05″) | 500 µrad (1′43″) | 800 µrad (2′45″) |
| > 1000 – 1600 | 25 µrad (5″) | 40 µrad (8″) | 63 µrad (13″) | 100 µrad (21″) | 160 µrad (33″) | 250 µrad (52″) | 400 µrad (1′23″) | 630 µrad (2′10″) |
| > 1600 – 2500 | 20 µrad (4″) | 31,5 µrad (6″) | 50 µrad (10″) | 80 µrad (17″) | 125 µrad (26″) | 200 µrad (41″) | 315 µrad (1′05″) | 500 µrad (1′43″) |
- Giá trị góc trong ngoặc tính chính xác từ µrad (1 µrad = 0,206″). NĐT in kèm AT′α làm tròn (ví dụ AT7 L 40–63: 315 µrad = 1′05″ → làm tròn 1′).
- **Quy luật kiểm chứng**: mọi ô theo dãy R10, mỗi cấp tăng × 1,6, mỗi khoảng L tăng thì ÷ 1,25 – đúng 103/104 ô. ⚠️ NĐT in **325** ở AT11, L 1600–2500 → dùng **315**.
- ATh (µm) = ATα × L × 10⁻³. Ví dụ AT8, L = 50 mm: 500 µrad × 50 × 10⁻³ = **25 µm** (NĐT ghi khoảng 20–32 µm cho cả khoảng L 40–63).

**Chọn cấp [KN]**: AT4–AT6 côn dụng cụ, côn Morse, côn trục chính chính xác; AT7–AT8 côn lắp ghép thông dụng (đầu trục 1:10, ổ côn 1:12); AT9–AT10 góc kết cấu gia công cắt gọt; AT11–AT12 góc không quan trọng. Góc **không ghi dung sai** theo dung sai chung ISO 2768 (A05 §3).

## 5. Lắp ghép côn trơn (NĐT mục 5.2, tóm tắt)
- Ba loại: **cố định** (có độ dôi, truyền mômen bằng ma sát – ép côn ngoài vào côn trong hoặc lắp nhiệt; tải lớn thì thêm then), **khít** (kín khí, nước, dầu – van nút, xu páp), **động** (có độ hở, định tâm chính xác, bù mòn bằng dịch dọc trục – ổ côn máy công cụ).
- Đặc tính lắp ghép quyết định bởi **vị trí hướng trục**: **mặt phẳng chuẩn** (vuông góc trục côn) và **khoảng cách chuẩn Zp** giữa các mặt chuẩn của hai côn. Độ dôi/độ hở tạo bằng **dịch chuyển dọc trục Ea** từ vị trí ban đầu đến vị trí cuối: độ dôi (hướng kính) ≈ Ea × C.
- Dung sai lắp ghép côn xác định từ dung sai khoảng cách chuẩn Tzp hoặc ngược lại từ dung sai đường kính và góc của từng côn.

## 6. Cách ghi côn và dung sai góc trên bản vẽ **[KN – ISO 3040, ISO 1119]**
- Côn: ghi **độ côn** bằng ký hiệu ▷ `1:10` trên đường dẫn song song trục, **hoặc** góc côn `α = 5°43′29″` (C04 §5). Thêm **đường kính tại mặt chuẩn** (có dung sai hoặc là kích thước lý thuyết) và **chiều dài côn**.
- **Phương pháp côn cơ sở (ISO 3040)**: độ côn và đường kính tại mặt chuẩn là **kích thước lý thuyết** (đóng khung), kèm dung sai **prôfin bề mặt** (⌓) – khuyên dùng cho côn lắp ghép chính xác. Phương pháp thông thường: ghi dung sai đường kính + dung sai góc `AT8` hoặc `5°43′29″ ± 30″`.
- Góc thường: `30° ± 10′`; góc một phía `45°⁺¹⁵′₀`.
- Côn Morse, 7:24: ghi tên côn, ví dụ `Côn Morse số 3`, `Côn 7:24 số 40`, kèm tiêu chuẩn.

## 7. Áp dụng trong phần mềm
- Mô hình côn: Inventor *Revolve* hoặc *Hole → Taper* (nhập góc); SolidWorks *Revolve* / *Hole Wizard → Tapered*. Nhập **góc côn hoặc góc nghiêng đúng như bảng §3** (không làm tròn 1:10 thành 5,7°).
- Bản vẽ: Inventor *Taper Symbol* trong *Leader Text* (ký tự ▷) hoặc *Annotate → Taper*; SolidWorks *Note* với ký hiệu côn. Dung sai góc: *Angular dimension → Tolerance*.
- Côn Morse, 7:24 có sẵn trong Content Center/Toolbox (Shaft parts / Tool holders) – kiểm tra đúng độ côn §3.2.
