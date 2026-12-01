---
id: E10
title: Nguyên tắc kết cấu (theo Orlop) – kinh tế và độ tin cậy, thống nhất hóa và tổ hợp hóa, sơ đồ lực, độ cứng, tránh định vị thừa, chi tiết đúc, chi tiết gia công cơ, lắp ráp, bảo dưỡng – dạng danh mục kiểm tra
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – nguyên tắc thiết kế theo P.I. Orlop, Cẩm nang cơ khí (Nguyên lý thiết kế) Tập 1, NXB Hải Phòng 2002–2003; bổ sung chéo với Shigley Ch.7, 11
nguon:
  - "Orlop Tập 1 (OCR trang PDF, số trang in = trang PDF + 2): Ch.1 tr.7–57 (nhiệm vụ, kinh tế, tuổi thọ, độ tin cậy, thống nhất hóa); Ch.4 tr.172–204 (độ cứng); Ch.5 tr.259–267 (nâng cao bền mỏi); Ch.10 tr.344–396 (cụm chi tiết); Ch.12 tr.442–460 (chi tiết đúc, Bảng 36, Hình 461); Ch.13 tr.468–512 (chi tiết gia công cơ); Ch.17 tr.591–609 (lắp ráp); Ch.18 tr.612–620 (phục vụ, ngoại hình)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: "verified ⚠️ nguồn là bản quét OCR – trích dẫn ý, không trích nguyên văn; 1 ô Bảng 36 in mờ"
tu_khoa: [nguyên tắc kết cấu, Orlop, tính công nghệ, thống nhất hóa, tổ hợp hóa, tu chỉnh, định vị thừa, tự chỉnh, sơ đồ lực, độ cứng, gân tăng cứng, độ vát thoát khuôn, đúc, đông cứng đồng thời, gia công cơ, đường thoát dao, lắp ráp, chống lắp sai, tháo gỡ, bảo dưỡng, độ tin cậy]
---

# E10 – Nguyên tắc kết cấu (Orlop Tập 1) – danh mục kiểm tra khi dựng mô hình 3D

> Orlop trình bày nguyên tắc bằng cặp hình **sai – đúng**; file này rút thành **quy tắc kiểm tra** để skill Inventor/SolidWorks áp dụng khi dựng mô hình và trước khi xuất bản vẽ (kết hợp **C08 §6, C10**, và rà soát DFM). Số trang là trang in của sách. Nội dung là nguyên tắc định tính; trị số định lượng chỉ ghi khi sách có bảng.

## 1. Mục tiêu và kinh tế của thiết kế (Ch.1, tr.7–16)
- Chỉ tiêu máy: năng suất, kinh tế, độ bền, độ tin cậy, khối lượng và lượng kim loại nhỏ, tiêu hao năng lượng, giá sửa chữa, mức tự động hóa, đơn giản và an toàn trong phục vụ, thuận tiện điều khiển và lắp ráp, thẩm mỹ. **Trọng số mỗi chỉ tiêu tùy chức năng máy** (máy năng lượng: hiệu suất; máy công cụ: năng suất, độ chính xác; máy đo: độ nhạy, ổn định; phương tiện bay: khối lượng).
- **Hiệu quả kinh tế quyết định bởi năng suất và tổng chi phí khai thác suốt đời máy**, giá thành chế tạo chỉ là một thành phần, thường nhỏ khi tuổi thọ dài (ví dụ tính của sách tr.10–11: tăng tuổi thọ, tăng sản lượng hiệu quả hơn nhiều so với giảm giá máy). → Không hy sinh tuổi thọ/độ tin cậy để giảm giá chế tạo.
- Hướng "khai thác không cần đại tu": tăng tuổi thọ chi tiết mòn; kết cấu **tổ hợp** cho phép thay cả cụm; có **bề mặt định vị không mòn** làm chuẩn khi thay chi tiết (tr.13).

## 2. Độ tin cậy (Ch.1, tr.32–36)
- Độ tin cậy trước hết do **độ bền và độ cứng**. Tăng bền không tăng khối lượng: hình dạng/biên dạng hợp lý, dùng tối đa độ bền vật liệu, chia tải đều cho các chi tiết. Tăng cứng: sơ đồ đặt tải đúng, bố trí gối đỡ hợp lý, hình dạng cứng.
- **Đưa điều kiện khai thác đúng vào kết cấu**: máy phải làm việc tin cậy cả khi bảo dưỡng chưa tốt; loại bỏ thao tác điều chỉnh, xiết lại, bôi trơn định kỳ khi có thể (cơ cấu tự bù mòn, bôi trơn tập trung/tự động, hệ thống dự phòng).
- Bảo vệ tự động chống quá tải; nhân đôi thiết bị phục vụ quan trọng (đánh lửa, điều khiển); thử bền tăng tốc trên giá thử đến mòn giới hạn hoặc phá hủy để phát hiện chỗ yếu; theo dõi máy trong khai thác là một phần công việc thiết kế.

## 3. Thống nhất hóa, tiêu chuẩn hóa, tổ hợp hóa (Ch.1 tr.39–58; Ch.10 tr.344–348)
- [ ] **Thống nhất** trong toàn kết cấu: kích thước danh nghĩa và kiểu lắp ghép, đường kính và bước ren, mối ghép then/then hoa, chi tiết kẹp chặt; giảm danh mục vật liệu, kiểu mạ phủ, kiểu mối hàn, dạng gia công hoàn thiện.
- [ ] Ưu tiên kích thước theo **dãy số ưu tiên** (A01 §7, D07).
- [ ] Chi tiết lặp lại nhiều lần và tốn công → làm **một kiểu** (ví dụ hai nửa vòng kẹp giống nhau, các khâu xích một kiểu).
- [ ] Thiết kế cụm thành **tổ hợp độc lập**: tháo ráp riêng, điều chỉnh, chạy thử và kiểm tra riêng; lắp song song; thay cả cụm khi sửa chữa.
- [ ] Cơ cấu cần độ chính xác tương hỗ (ăn khớp bánh răng, đồng trục gối đỡ) đặt **trong một thân chung**, gia công gối đỡ một lần gá (tr.346–348, 387).
- [ ] **Tính kế thừa kết cấu** (tr.58): dùng lại cụm đã kiểm chứng trong khai thác.

## 4. Tránh tu chỉnh và định vị thừa (Ch.10 tr.348–349, 373–392)
- [ ] **Không gá đặt/định vị chi tiết "theo vị trí" khi lắp** (khoan chốt tại chỗ, chỉnh rồi bắt vít): mất tính đổi lẫn, sau mỗi lần tháo phải chỉnh lại. → Định tâm bằng bề mặt/lỗ đã gia công trước trên thân (vai, lỗ định tâm, rãnh dẫn hướng), cố định dọc trục bằng vòng chặn (D05) thay cho vít/chốt khoan tại chỗ.
- [ ] **Không ghép một chi tiết theo hai bề mặt cùng lúc** theo cùng một phương (siết đồng thời hai mặt, định tâm kép, cố định kép): đòi hỏi chính xác rất cao hoặc tu chỉnh. Nếu bắt buộc, dùng đệm đàn hồi/đệm kim loại mềm dày hơn hốc.
- [ ] **Cố định dọc trục tại một điểm**, phần còn lại tự do giãn nở (chốt hai gối: ngàm một đầu; trục trên hai ổ: một ổ cố định – E03 §2, E06 §8). Bánh răng chữ V: chỉ một bánh định vị dọc trục, bánh kia tự lựa theo răng.
- [ ] Then bằng: chỉ lắp khít **mặt làm việc**, để hở mặt đầu và mặt đáy (không tu chỉnh theo toàn bộ chu vi).
- [ ] Nguyên tắc **tự chỉnh** (tr.373): cho phép chi tiết tự lựa (khớp cầu, then hoa, đệm đàn hồi) để bù sai lệch chế tạo và biến dạng.
- [ ] Mối ghép côn **không** dùng khi cần giữ chặt chẽ vị trí dọc trục (vị trí phụ thuộc lực siết, độ chính xác côn, mòn) (tr.392).
- [ ] Phần làm việc/chịu mòn làm **chi tiết riêng dễ thay** bằng vật liệu chịu mòn (ống lót dẫn hướng, đế van, sơ mi xi lanh) thay vì gia công trực tiếp trên thân đúc lớn (tr.386–387).
- [ ] Giảm số mối ghép trung gian giữa các bề mặt quyết định độ chính xác (mỗi mối ghép là một nguồn sai số); định tâm trực tiếp chi tiết làm việc vào chi tiết đối tiếp (ví dụ van định tâm trực tiếp tại đế, H7/g6 – tr.387–388).

## 5. Sơ đồ lực và độ cứng (Ch.10 tr.350; Ch.4 tr.182–204)
- [ ] **Sơ đồ lực hợp lý**: lực cân bằng trên quãng ngắn nhất, các bộ phận chủ yếu chịu kéo, nén hoặc xoắn; tránh để thân/khung dài không cứng nhận lực của bộ truyền (ví dụ vít tải tr.350).
- Phương pháp tăng cứng không tăng khối lượng (tr.182–183):
  - [ ] Thay uốn bằng kéo/nén (hệ giàn, thanh giằng ngang và chéo).
  - [ ] Bố trí gối đỡ hợp lý, tránh dạng đặt tải bất lợi; tận dụng độ cứng chi tiết lân cận.
  - [ ] Tăng mômen quán tính tiết diện mà không tăng diện tích (tiết diện rỗng, hộp).
  - [ ] **Gân tăng cứng làm việc tốt nhất khi chịu nén**.
  - [ ] Gia cường đoạn ngàm và đoạn chuyển tiếp tiết diện.
  - [ ] Chi tiết dạng hộp: dùng vỏ, vòm, cầu; dạng đĩa: côn, chén, gân; dạng tấm: kết cấu hộp, hai lớp, tổ ong.
- [ ] Tính đến **độ đàn hồi của hệ** khi phân tải (ví dụ hai ổ trên moay-ơ mềm: ổ ở vùng cứng nhận gần hết tải – thêm vách gia cường moay-ơ, tr.381).

## 6. Chi tiết đúc (Ch.12 tr.442–460)
- [ ] Đơn giản hóa hình dạng vật đúc; **chia vật đúc lớn phức tạp thành nhiều phần**; phần lồi của thân làm tháo rời được; cân nhắc kết cấu đúc – hàn (tr.442–443).
- [ ] **Độ vát thoát khuôn (độ vát tạo hình chuẩn – Bảng 36, tr.444)**:

| Chiều cao trên mặt ráp khuôn h (mm) | Góc vát α | tg α | h·tg α (mm) |
|---|---|---|---|
| dưới 20 | 3° | 0,052 | dưới 1 |
| 20–50 | 1°30′ | 0,026 | 0,5–1,25 |
| 50–100 | 1° | 0,0175 | 0,9–1,8 |
| 100–200 | 45′ | 0,013 | 1,3–2,6 |
| 200–800 | in mờ "3′" ⚠️ (tg α = 0,010 ứng với ≈ 34′) | 0,010 | 2–8 |
| 800–2000 | 20′ | 0,006 | 5–12 |
| trên 2000 | 15′ | 0,004 | trên 8 |

- [ ] **Độ vát kết cấu** (lớn hơn độ vát tạo hình, cho đẹp và dễ đúc – Hình 461): thành cao < 30 mm: 1:5; 30–200 mm: 1:10; 200–500 mm: 1:20; > 500 mm: 1:50. Trên bản vẽ vật đúc lớn nên chỉ dẫn độ vát hoặc dùng độ vát kết cấu (tr.445).
- [ ] **Co ngót và ứng suất co ngót**: ứng suất sinh ra do chênh nhiệt độ giữa các thành khi đông đặc; thành mỏng hẹp bên trong nguy hiểm. Giảm bằng: thành dày đều, vách/thành dạng cong (dễ biến dạng theo hướng co), gân bố trí đúng hướng (tr.445–448).
- [ ] **Nguyên tắc đông cứng đồng thời** (gang, thép): thành dày đều; giảm tiết diện phần tỏa nhiệt kém (thành bên trong). Hợp kim tính đúc kém: **đông cứng định hướng** – tiết diện tăng dần về phía đậu ngót (tr.448–449).
- [ ] Vật đúc cho máy chính xác cần **hóa già nhân tạo** (ứng suất dư làm biến dạng sau 2–3 năm nếu không xử lý) (tr.446, 449).
- [ ] Lỗ chính xác (lỗ van, lỗ dẫn hướng) không làm trực tiếp trong vùng tập trung vật liệu của vật đúc (rỗ, xốp) – dùng ống lót/thân riêng (tr.348).

## 7. Chi tiết gia công cơ (Ch.13 tr.468–512)
- [ ] **Chỉ ghi dung sai ở kích thước lắp ghép/chức năng; chọn cấp chính xác thấp nhất** thỏa mãn đổi lẫn và chức năng. Bề mặt không ảnh hưởng hoạt động (có khe hở lớn, ví dụ 0,5 mm) không cần cấp chính xác cao (ví dụ có thể dùng H8, h11 – tr.475).
- [ ] **Đường thoát dao và đường vào của dao** (tr.479–486): đủ chỗ cho dao tiện ren, đá mài, dao phay răng; mặt cần mài không trùng mặt đầu vai/moay-ơ (để rãnh thoát hoặc lùi mặt đầu một khoảng s); hốc cụt khó gia công → kết cấu thân nhiều phần để gia công thông suốt.
- [ ] **Phân chia bề mặt có độ chính xác khác nhau** (tr.487–490): bề mặt chính xác tách khỏi bề mặt thô kề cận.
- [ ] **Cách ly bề mặt gia công với bề mặt thô** một khoảng k lớn hơn sai lệch vị trí có thể của phôi đúc/rèn (k phụ thuộc độ chính xác và kích thước phôi – tr.491–492).
- [ ] **Gia công trong một lần gá** các bề mặt cần đồng trục/vuông góc tương hỗ; gia công phối hợp (gia công chung các chi tiết lắp với nhau) khi cần (tr.492–495).
- [ ] Bề mặt tì của đai ốc/đầu bu lông ở mối ghép quan trọng phải gia công (tránh cong bu lông) (tr.487); tránh mặt cần gia công nằm sâu trong khoang.
- [ ] Tránh lực cắt một phía làm lệch dao (mũi khoan ra/vào trên mặt nghiêng), tránh biến dạng chi tiết mỏng do lực cắt/lực kẹp (tr.500–503).
- [ ] **Rút gọn danh mục dao**: thống nhất bán kính góc lượn, kích thước rãnh, mép vát, đường kính lỗ ren (tr.506–509).

## 8. Lắp ráp (Ch.17 tr.591–609)
- [ ] Vị trí chi tiết trong cụm, cụm trong máy xác định bằng **chuẩn lắp ráp và bộ phận định vị đã gia công trước**; hạn chế nguyên công thủ công (rà, tu chỉnh) (tr.591).
- [ ] **Tháo độc lập**: tháo một chi tiết/cụm không phá vỡ cụm khác cần kiểm tra (ví dụ bánh răng và trục cố định riêng; nắp ổ không bắt chung bu lông xuyên với thân) (tr.600).
- [ ] Trục lắp nhiều chi tiết với H7/h6 hoặc H7/g6: **trục trơn** có lợi hơn trục bậc về chế tạo. Lắp vào **hai đai lắp ghép**: chi tiết vào đai thứ hai trước một đoạn dẫn hướng ~2–3 mm rồi mới vào đai thứ nhất; tránh vào cả hai đai cùng lúc (tr.602).
- [ ] **Bộ phận tháo gỡ bắt buộc** ở mối ghép có độ dôi, mối ghép dùng keo kín, chi tiết khó tiếp cận, mối ghép chịu tải chu kỳ (bị bám dính/ăn mòn ma sát): vành, rãnh cho vam, lỗ ren tháo, gờ (tr.602).
- [ ] **Chống lắp sai** (tr.605–607): chi tiết không đối xứng mà lắp được hai cách → làm đối xứng hoàn toàn ("lắp thế nào cũng được") hoặc có chốt khống chế/bu lông bố trí lệch (lệch một bu lông 5–10° là đủ); vít cấy hai đầu khác ren thì khác bước hoặc khác đường kính; đai ốc, vòng đệm vát hai phía.
- [ ] **Đường vào dụng cụ** (tr.608–610): đủ khoảng trống cho cờ lê (ưu tiên vặn bằng chìa mặt đầu/đầu khẩu, bắt buộc khi lắp cơ khí hóa); đầu bu lông chống xoay khi xiết đai ốc; mép vát dẫn hướng để chụp đầu khẩu.
- [ ] **Điểm móc cẩu** (tr.610–611): treo một điểm chỉ khi trọng tâm thấp và nằm trên phương dây; chi tiết rộng treo ≥ 2 điểm; chi tiết thấp, rộng và dài treo 3–4 điểm; dùng bu lông vòng theo tải; không dùng móc đúc tự thiết kế thiếu dự trữ bền.

## 9. Thuận tiện phục vụ, phòng hư hỏng, ngoại hình (Ch.18 tr.612–620)
- [ ] Đơn giản hóa tháo/ráp mối ghép tháo thường xuyên: đoạn dẫn hướng vê tròn, mép vát dẫn, côn dò tìm/côn thu hút cho lắp "mò".
- [ ] Đường dầu phải **làm sạch được**: bịt bằng nút tháo được, không bịt cứng.
- [ ] Bu lông/đai ốc tháo thường xuyên: lục giác cao, độ cứng cao; **thống nhất cỡ lục giác** để giảm danh mục chìa vặn; chi tiết ren trái phải có dấu phân biệt; chi tiết rời (nắp quan sát…) nối cơ cấu với máy để không thất lạc.
- [ ] Bảo vệ chi tiết giòn, bề mặt chính xác: mép vát lớn hơn đường kính then hoa, chốt định vị thụt vào; có cơ cấu dự phòng khi chi tiết chịu ứng suất cao bị gãy (vòng hãm chặn hành trình, ống then hoa bảo vệ trục xoắn).
- [ ] **Khóa liên động** loại trừ thao tác sai (cơ cấu sang số không đóng đồng thời hai cấp; nút ấn làm thụt vào).
- [ ] Ngoại hình: tránh gân/hốc đọng nước, bụi; ưu tiên gân trong, nắp phẳng hoặc hơi lồi, vít đầu chìm; bộ phận điều khiển bố trí gần chỗ làm việc trên bảng chung; màu sơn dịu (máy trong nhà màu sáng; ngành thực phẩm, y tế màu trắng/ngà) (tr.618–620).

## 10. Áp dụng trong skill Inventor / SolidWorks
- Chạy danh mục §3–§9 như **bước rà soát trước khi xuất bản vẽ** (cùng C10 checklist bản vẽ). Ghi kết quả rà soát (đạt/không đạt/không áp dụng) vào thuyết minh hoặc báo cáo kiểm tra.
- Inventor 2021: dùng *iLogic* để kiểm số loại kích thước ren/lỗ/bán kính lượn trong chi tiết (thống nhất hóa §3, §7); *Draft Analysis* kiểm độ vát đúc (§6); *Interference/Contact* trong lắp ráp kiểm đường vào dụng cụ (§8).
- SolidWorks 2024: *Draft Analysis*, *Thickness Analysis* (thành dày đều §6), *DFMXpress* (đường vào dao, lỗ sâu – §7), *Hole Wizard* với danh mục lỗ chuẩn của cơ quan (thống nhất §3).
- Đây là nguyên tắc định tính: khi xung đột với yêu cầu chức năng hoặc tiêu chuẩn cơ quan, **yêu cầu chức năng và tiêu chuẩn cơ quan được ưu tiên**; ghi rõ lý do ngoại lệ.
