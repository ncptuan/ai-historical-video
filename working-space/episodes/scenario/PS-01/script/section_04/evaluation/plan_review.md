# PS-01 — chương 04 — review kế hoạch dựng (2026-12-16)

Người review: Claude (Sonnet 5.5), không phải agent đã lập kế hoạch (R11.1). Đã đọc: `plan.md`, `chapters.json`, `script.vi.txt`, `script-trace.md`, `evaluation/review.md` và `script-check.md`, `evidence.md`, research (c21, c24, c41, c46, c47), và mở bốn ảnh e36, e37, e38, e40 cùng PDF Donzé 2011 (bản Pháp, unine.ch).

## Kết luận

Kế hoạch lập đúng nhịp và trung thực ở chỗ chính (16,0% đúng chữ trên e37; 22,8% và 75–80% cũng có trên e37; 13,4 và 225,9 đúng trên e36). Ba chỗ làm hình nói sai hoặc nói thiếu: e36 đặt dưới câu "vỏ phi kim loại" mà trang không có chữ đó; e40 rơi dưới "mười sáu phần trăm" mà biểu đồ không in số 16 và có đỉnh ~29% dễ nghe nhầm với "hai mươi ba"; và 27 giây (04-12…04-17) chỉ có mực và một trang mờ. Sau khi chủ kênh trả lời cả bốn mục A, `check_plan.py` thoát 0 (28 câu, 16 nét, 7 câu có ảnh rơi). Kế hoạch **chưa được duyệt**: chờ chủ kênh nói (G-gate).

Đếm: **A = 4 (đóng 4), B = 7 (đóng 7), C = 3 (mở 3, không chặn).**

`check_plan.py` báo trước khi tôi sửa: 14 dòng "clears … not on the desk", mật độ sai ở 04-9…04-11, và `plan.md` đọc sai số (3/28 câu có ảnh, 6 nét). Không có dòng nào báo `vi` lệch kịch bản, nên kế hoạch không cũ so với `script.vi.txt` lúc bắt đầu.

## A. Chặn và của chủ kênh

**A1. Ảnh nền: e36, e37, e40 (04-4, 04-6, 04-9…04-11, 04-18, 04-19).**
- Câu 04-4 "vỏ phi kim loại" đứng trên e36. Mở ảnh: e36 là bốn dòng "…la valeur des exportations de ce type de produits… 13.4 millions… 225.9 millions…", không có chữ "non-métalliques". Chữ đó nằm ở e37 (dòng 1, dòng 3–4, dòng 5–6). Kế hoạch tự ghi cờ "chữ không tìm thấy trên ảnh" nên không có nét.
- e37 lại được dùng cho nét ở 04-7, 04-18, 04-19 dù trace không ghi evidence ở 5.1, 9.2, 10.1 (chỉ ghi cờ).
- e40 rơi dưới 04-6 rồi mờ, không nét. Biểu đồ không in 16.0; đường đỏ năm 1985–1990 đọc bằng mắt 12–19%, đỉnh ~29% năm 1993. Người xem thấy một biểu đồ dưới "mười sáu phần trăm" mà không có chỗ nào để nhìn. Còn lời 04-18 nói "khoảng hai mươi ba" (22,8% là trung bình 1990–1995, không phải đỉnh năm).
- Phương án: (a) e37 rơi ở 04-4, e36 ở 04-9, bỏ e40; (b) như (a) nhưng giữ e40 mờ ở 04-9; (c) giữ nguyên.
- **Chủ kênh chọn (a).** Đã làm: trace 3.1, 4.1 → e37 (bỏ e40), 5.1, 9.2, 10.1 ghi e37; nét "non-métalliques" ở 04-4 (hai dòng: cuối dòng 3 + đầu dòng 4, vì dòng 1 của crop bị cắt nửa trên).

**A2. Chuỗi không ảnh mới: 04-11…04-28 (~78 s) và mở chương 0–13 s.**
Trước khi sửa: ảnh mới cuối cùng rơi ở 04-9 (33,2 s), đến hết chương (120,9 s) là ~88 s không ảnh mới. 04-12…04-17 (44→71 s, 27 s) chỉ có mực giấy và e37 mờ. 04-27/28 là câu nói "hai việc then chốt" mà không có trang nào. Theo R2, không vá bằng ảnh cho đẹp. Trang Donzé công khai có đoạn thật, nên theo quyền thu thêm tôi đã lấy bốn crop (đã ghi `evidence.md`, `check_evidence.py` thoát 0):

| id | trang | chữ | chứng minh | không chứng minh |
|---|---|---|---|---|
| e61 | tr. 13 in | "marge bénéficiaire importante … ce n'est pas par son impact financier que la Swatch est un produit important, mais … en tant qu'objet de marketing" | Donzé: Swatch có biên lợi nhuận đáng kể; quan trọng vì marketing, không vì tác động tài chính | chữ "nguồn lợi lớn", "áp đảo" (cách nói của research, bản tiếng Anh chưa mở lại); ảnh nói thêm vế marketing mà lời không nói |
| e62 | cuối tr. 11 in | "Ces chiffres ne correspondent que très imparfaitement … produits d'autres marques, même si leur part est sans doute très faible" | số chỉ gần đúng; có hàng hãng khác nhưng nhỏ | chiều "thấp" (nằm ở e63) |
| e63 | đầu tr. 12 in | "toutes les Swatch ne sont pas comprises … les montres vendues sur le marché suisse … y échappent" | thiếu Swatch bán trong Thụy Sĩ | lời cố ý không nêu dòng kim loại, ảnh có "ligne Ivory" |
| e64 | Résumé, tr. 3 | "nouvelle stratégie marketing … restructuration / globalisation du système de production … source de compétitivité" | hai trục của Donzé: marketing và sản xuất | "then chốt", "thương hiệu", "ETA"; là tóm tắt bài, không phải kết luận |

Phương án: (a) dùng cả bốn và e38 (Omega cắt mẫu, đã có) ở 04-12/13 e61, 04-14/15 e62, 04-16 e63, 04-27 e64, 04-28 e38; (b) chỉ e61–e63; (c) không thêm. **Chủ kênh chọn (a).** Trace 7.1, 7.2, 8.1–8.3, 13.2, 13.3 đã cập nhật.
Không đóng được: trang swatchgroup.com (c21, "tia lửa") không mở được từ máy này (curl mã 000), nên câu 04-2 vẫn không có ảnh chứng minh lời hãng. Câu "dồn về ETA" (04-28, c41) không có trang nào nói riêng cho Omega.

**A3. Lời 04-15 đối chiếu e62.**
Lời: "Trong con số có cả hàng của hãng khác, nên có thể cao." e62 và research c47: Donzé ước phần hãng khác "sans doute très faible". Người đọc tiếng Pháp trên hình thấy lệch; lời nghe thiên về "cao". Phương án: (a) thêm "dù Donzé ước phần này rất nhỏ"; (b) giữ lời, chỉ nét ở "très imparfaitement". **Chủ kênh chọn (a).** Đã sửa `script.vi.txt` (04-15) và `script-trace.md` 8.2. Số câu vẫn 28. Chưa có `voice-parts/` nên chưa có file nào "stale": khi render giọng, dùng bản script mới.

**A4. Mở chương 0–13 s (04-1…04-3) không ảnh.**
Ảnh sẵn có: e05 (cùng mẫu GB101) hoặc e06 (minh hoạ, ảnh 2020) cho "tia lửa của cả ngành". Cả hai chỉ cho thấy một chiếc đồng hồ nhựa, không chứng minh lời hãng (theo R12.7 nhãn nằm trên hình, không thêm vế lời). Phương án: giữ mực giấy; e06 nhãn "minh hoạ"; e05 nhãn "cùng mẫu". **Chủ kênh chọn giữ mực giấy.** Ảnh đầu tiên là e37 ở 04-4 (~13 s).

## B. Lỗi của kế hoạch (đã tự sửa)

| # | Lỗi | Đã làm |
|---|---|---|
| B1 | Mật độ "vừa" ở 04-9, 04-10, 04-11 trong khi bàn có 2 ảnh (thưa theo quy ước) | đổi thành thưa; 04-16 sau khi sửa có 2 ảnh nên thưa |
| B2 | 14 mục `clear` của nhóm mực giấy (gQ, gSpark, gDonze, gDef, gCaveat, gDonze2, gErr, gHundred, gOpinion, gSplit, gConc…) ghi như ảnh rời bàn nhưng chưa từng nằm trên `desk` | bỏ khỏi `clear` (phạm vi nhóm đã có ở `ink_plan.from/until`; bước render `doodles.py` tự thêm `clear_at`, như chương 03) |
| B3 | `plan.md` đọc "4/28" câu có ảnh rơi, nhưng JSON chỉ có 3 câu rơi (04-4, 04-6, 04-9; 04-10 là giữ); "5 câu có nét" còn 6 nét/5 câu; "Nét mực: **6**" in đậm nên máy đếm không đọc được | dựng lại `plan.md` từ JSON: 7/28 câu rơi, 16 nét (đen 16, đỏ 0), 13 câu có nét |
| B4 | Cờ nói khoảng trống "đóng được nếu…" khi JSON vẫn thiếu | cờ viết lại theo quyết định đã chốt; cờ "thiếu ảnh" ở 04-12…04-16, 04-27, 04-28 bỏ vì đã có ảnh |
| B5 | Nhóm mực giấy vẽ lại cả câu ở chỗ có ảnh để pick (gDef ở 04-4, gDonze2, gErr, gRest ở 04-27) | bỏ; chỉ giữ giấy ở 04-5, 04-8, 04-17, 04-20…04-26 và nửa "→ ETA" ở 04-28 |
| B6 | 04-6 phải kèm `paper` ở e40 và e37; e37 nay chỉ rơi một lần ở 04-4 | sfx dựng lại theo `lands` và `marks`: một `paper` mỗi lần ảnh rơi, một `pen` mỗi nét, một `tick` ở 16,0% |
| B7 | Thời điểm: sau khi đổi lời 04-15 (+1,76 s ước lượng), mọi thời điểm từ 04-16 lệch | dời theo ước lượng; tổng 122,65 s; đoạn 2 = 35,41 s, đoạn 3 = 43,88 s; `timing_note` viết lại |

Đoạn dựng: cắt ở ranh giới câu, không mở bằng đại từ thiếu danh từ (đoạn 2 mở "Swatch lớn thật.", đoạn 3 mở "Còn theo Donzé"). Đoạn 2 sát sàn 30 s khi có giọng thật.
Nét cuối chương: nét của 04-28 bắt đầu ở 117,3 s, câu kết thúc ở 122,65 s: không có nét nào chạy quá `TAIL`.

## C. Thiếu cho bước build

| # | Thiếu | Gợi ý |
|---|---|---|
| C1 | `check_plan.py` coi mục `clear` của nhóm mực giấy là ảnh rời bàn, và đếm tiếng `pen` của nét giấy so với số nét trên ảnh. Chương 03 (đã duyệt) cũng báo lỗi cùng kiểu | để chủ kênh quyết: sửa checker bỏ qua `clear.ink`, hoặc đổi schema. Chương này không còn mục như vậy nên checker thoát 0 |
| C2 | Nét trải hai dòng (04-4 "montres non-" + "métalliques"; 04-13; 04-27) | bước render phải viết `box` hai khung cho một nét; `build_part.py` đã nhận `box` là danh sách |
| C3 | Chưa có `words.json` (căn từ) cho chương 04 | sau khi render giọng chạy `tools/align`; đến lúc đó mọi `timing` là `estimated` |

## Mục không nhắc cũng không đổi

- 04-25 "Nhưng chưa đủ để nói Swatch vô nghĩa." là ý kiến không có "theo mình" riêng (nối liền 04-24, có "theo mình"). Cờ có sẵn; script-check không coi là lỗi. Chủ kênh quyết nếu muốn thêm chữ.
- 04-19 dài ~10 s chỉ có một nét "75-80%": chấp nhận, cờ có sẵn.
- 04-4 "phần lớn là Swatch": trang e37 không nói; e62 (hãng khác "très faible") gần ý, nhưng đến sau 20 s. Lời có hedge. Cờ có sẵn.

## Tình trạng sau khi sửa

| Mục | Câu trả lời / việc | File đã đổi |
|---|---|---|
| A1 | e37 rơi ở 04-4, e36 ở 04-9, bỏ e40 | `chapters.json`, `plan.md`, `script-trace.md` |
| A2 | dùng e61–e64 (mới) và e38 | `evidence.md` (+4 hàng, +4 ảnh), `chapters.json`, `plan.md`, `script-trace.md` |
| A3 | thêm "dù Donzé ước phần này rất nhỏ" ở 04-15 | `script.vi.txt`, `script-trace.md`, `chapters.json` |
| A4 | giữ mực giấy ở mở chương | không đổi |
| B1–B7 | đã sửa như bảng trên | `chapters.json`, `plan.md` |
| C1–C3 | mở | — |

Mở: render lại giọng **toàn chương** (28 file `s_001`…`s_028`) từ script mới, trong đó `s_015.mp3` là câu đã đổi lời, rồi đo lại thời điểm bằng ffprobe và căn từ. Chưa có voice-parts nên mọi thời điểm ở chương này còn là ước lượng.

## Không kiểm

- Không nghe được âm thanh (chương chưa có `voice-parts/`); mọi giây là ước lượng.
- Không mở bản tiếng Anh MPRA của Donzé (research trích "overwhelming role", "nguồn lợi lớn" từ đó), nên chưa xác nhận chữ "nguồn lợi lớn". Không mở trang swatchgroup.com (không kết nối được). Không mở lại nguồn gốc của e38.
- Không kiểm khung 9:16 thật trên bản dựng: các crop e61–e64 mở ở kích thước gốc (rộng 1301 px), chữ đọc được; e37 dòng 1 bị cắt nửa trên nên nét 04-4 đặt ở dòng 3–4.
- Không so từng nét với toạ độ `box` (bước render viết).

## Vòng 2 (2026-12-16, sau câu trả lời về ba mục còn lại)

| Mục | Quyết định / việc | File |
|---|---|---|
| 04-25 thiếu "theo mình" riêng | chủ kênh chấp nhận | không đổi |
| 04-27 | e64 (tóm tắt bài) yếu: đổi sang e70 (kết luận của Donzé mục 2.2: Swatch lớn về marketing, phục hồi "d'abord" nhờ chuyển đổi sản xuất). Hai nét: "stratégie marketing", "transformation du système de production". Lời giữ nguyên ("thương hiệu" gần "marketing"; chủ kênh có thể đổi) | `evidence.md` (e70), `chapters.json`, `script-trace.md` 13.2, `plan.md` |
| 04-28 "dồn về ETA" | dùng e65 (do lượt review chương 05 thu): Omega, Longines "doivent s'approvisionner auprès d'Eta SA"; e65 hạ cánh giữa câu, nét ở "ETA"; bỏ nét giấy "→ ETA". Trang nói riêng Omega và Longines, không nói ETA là nơi duy nhất | `chapters.json`, `script-trace.md` 13.3, `plan.md` |
| Id | e68 bị phiên khác dùng cho ảnh Omega nên ảnh của tôi đổi thành e70 | — |

Câu hỏi của chủ kênh về 04-16 ("thiếu Swatch bán ngay trong Thụy Sĩ, nên cũng có thể thấp"): trả lời trong cuộc trò chuyện; lời câu 04-14…04-16 chưa đổi, chờ chủ kênh chọn.

Vòng 3 (2026-12-16): chủ kênh chọn sửa 04-14 thành "Con số này chỉ là ước tính, và nếu dùng nó để đo riêng Swatch, nó có thể lệch cả hai phía." (vẫn một câu, 28 câu). Đã sửa `script.vi.txt`, `script-trace.md` 8.1, `chapters.json` (thời điểm từ 04-15 dời theo ước lượng), `plan.md`. Render lại `s_014.mp3` (cùng `s_015.mp3`) và đo lại thời điểm.

Vòng 4 (2026-12-16): sửa 04-16 thành "Nhưng thiếu Swatch bán ngay trong Thụy Sĩ, nên so với riêng Swatch, con số cũng có thể thấp." Render lại `s_016.mp3`.
