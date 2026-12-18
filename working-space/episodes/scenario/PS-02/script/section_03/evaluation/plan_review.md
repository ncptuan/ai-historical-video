# Review kế hoạch dựng — PS-02 chương 03 "Bốn chiếc đồng hồ và người mua" (vòng 1, 2026-12-18)

## Kết luận ngắn

Plan chưa duyệt được ngay. Phần ảnh–lời–nét mực thì ổn sau khi sửa, nhưng còn hai việc chỉ chủ kênh và audio mới đóng được: **audio** (câu 1 bị tách làm hai file, câu 9 vừa đổi lời) và **trace** (32 hàng cho 26 câu). Ngoài ra có 5 quyết định của chủ kênh (nhóm A).

**Plan cũ so với file đã đổi.** `check_plan.py` báo trước tiên: câu **03-9** trong `chapters.json` còn "theo lời Lange," trong khi `script.vi.txt` (commit 61d7038) đã bỏ. Tôi sửa `vi` theo script và đặt `audio.stale` cho 03-9. `s_010.mp3` phải render lại; mọi thời điểm từ câu 9 trở đi là cũ cho tới khi đó.

Số liệu: **A 6 mục** (đều chờ chủ kênh), **B 9 mục** (đã sửa hết), **C 2 mục**.

## Đã mở và đối chiếu từng ảnh

e19, e25, e26, e27, e29, e10 (mở và đọc); e37–e42 (mới chụp, mở và đọc). Các nét `chữ` đều có chữ thật trên ảnh: e25 "We didn't have any watches…" (ngắt hai dòng), e19 "7. Dezember 1990", "im Zuge einer substanziellen Kapitalerhöhung", "mehrheitlich", e26 "luxury goods", tên ba hãng, e27 "2003" và "remaining 10% interest", e29 "7 December 2001 … returns to the historical building". Trên e10 đúng ba ô ngày "25" ở Lange 1, Arkade, Saxonia; Tourbillon không có; Arkade là mặt chữ nhật thứ hai từ trái.

## A. Chặn và của chủ kênh

**A1. Trace cũ hơn script (và chưa có e37–e42).** `script-trace.md` có 32 hàng, script 26 câu (2.1/2.2 thành ba câu, 4.1/4.2 gộp, 6.2 đổi nội dung, 13.x/14.x/16.x gộp; câu 9 vừa đổi lời). Tôi đã gán claim và ảnh theo lời từng câu (cột `trace_row` trong JSON). Cần: căn lại trace theo 26 câu, giữ nguyên claim và kind, thêm e37 (c26), e38 (c28), e39–e40 (c32), e41 (c41, c32), e42 (c36). Trace là của người viết kịch bản nên tôi không đụng khi chưa có "ừ". **Đề xuất: đồng ý.** Đến lúc đó `check_plan.py` còn báo "32 rows".

**A2. Khoanh người trên e07 (câu 4).** Nét `circle` trên người đàn ông cận cảnh với chú giải "Blümlein". Trên ảnh không có chữ nào xác nhận tên; nhận diện chỉ dựa vào chú thích của hãng (evidence.md). Nét mực đen = khẳng định sự thật. Phương án: (a) giữ nét; (b) bỏ nét, giữ ảnh, ghi chú thích hãng vào dòng ref ("ảnh press kit, chú thích hãng: Blümlein, 24.10.1994"); (c) giữ nét cộng nhãn "theo chú thích của hãng". **Đề xuất: (b).** Đang để (a) cho tới khi anh chọn.

**A3. e03 ở câu 19** ("Một năm sau, hãng dọn về toà nhà đó"). Ảnh 2018, evidence.md ghi không chứng minh là toà nhà ấy; e29 chỉ nói "historical building". Plan đang có nhãn tay "Glashütte hôm nay (ảnh 2018)". Phương án: (a) giữ ảnh và nhãn; (b) bỏ e03, câu 19 chỉ còn e29; (c) đổi lời. **Đề xuất: (a)** (ảnh nhỏ, có nhãn, e29 mang nét chính). Không đổi lời.

**A4. Ảnh rủi ro bản quyền cao chưa có quyết định (R9.4):** e07, e10 (press kit hãng), e12 (Dr. Crott/Fratello), e13 (đại lý), e14 (SJX, có watermark "WatchesBySJX.com" ngay trên ảnh). Chủ kênh mới chấp nhận e06 ở chương 2. Phương án: chấp nhận cả năm; chấp nhận e07, e10 và bỏ e12–e14 (câu 6 chỉ còn e10 với nét Arkade; mất ba ảnh "cùng mẫu"); hoặc thay riêng e14. **Đề xuất: chấp nhận e07, e10 (cùng loại e06); bỏ e14 hoặc thay vì watermark; e12, e13 tuỳ anh.**

**A5. Lời hứa chương 2 chưa được nói ra.** 90%/10% được trả bằng ảnh và chữ ở câu 16 (e39: "90 per cent of A. Lange & Söhne") và câu 17 (e41: "The Lange family owns the remaining 10 per cent"); nét đỏ "đa số = ?" gieo ở câu 11. Nhưng không câu nào trong lời nói đó là đáp án cho câu hỏi "đa số là bao nhiêu?" mà chương 2 bảo "mình sẽ quay lại". Tôi không viết lời. Phương án: (a) giữ như hiện tại, chỉ có ảnh và nét; (b) thêm một vế vào câu 17, ví dụ "…do gia đình Lange giữ. Đó là đáp án cho câu hỏi đa số là bao nhiêu." (chỉ là gợi ý, lời do anh chọn). **Đề xuất: (b)**, vì chủ kênh đã dặn chương 3 phải trả (2026-12-17); nếu chọn, cần render lại `s_018.mp3`.

**A6. Bàn trống ở phần kết (câu 23–26, 24,8 s) và quãng 100,55 → 136,71 s (36,2 s) không có ảnh mới.** Trên bàn lúc đó: câu 21–22 e27, câu 23–26 trống, chỉ có nét giấy đỏ. Đây là phần ý kiến, theo thiết kế outline; nhưng là quãng dài nhất của chương. Không có ảnh nào chứng minh "tên và tinh thần là của gia đình" (R2). Phương án: (a) giữ nét giấy đỏ (đề xuất); (b) thêm một ảnh minh hoạ nhỏ có sẵn (e04 chân dung F. A. Lange, e05 tượng Walter Lange 2023) kèm nhãn; ảnh chỉ trang trí, không chứng minh gì. **Đề xuất: (a).**

Ghi thêm (không cần quyết): e27 có tiêu đề "Full ownership of Van Cleef & Arpels and A. Lange & Söhne" và dòng "remaining 20%" của Van Cleef nằm ngay trên dòng 10%; nét gạch chỉ ở dòng 10% nên giữ. e25 không có năm 1990 trên ảnh; "năm 1990" trong lời lấy từ c21 và trang hãng.

## B. Lỗi của plan (đã sửa)

| # | Câu | Việc |
|---|---|---|
| B1 | 03-9 | `vi` theo script mới, `audio.stale`, `timing_note`, cờ "audio cũ" |
| B2 | 03-7 | Thêm e38 (trang hãng, "files its first patent as early as 1992: the outsize date"), nét gạch; bỏ nét giấy "1992" (câu này trước là "thiếu ảnh") |
| B3 | 03-8 | Thêm e37 (TimeZone, Blümlein 2.1999: "few hundreds … 3.000"); bỏ nét giấy; chỉ pick hai cụm, không pick "7.500" (lời không nói) |
| B4 | 03-14 | Thêm e40 (thông cáo Richemont: Mannesmann bán sau khi Vodafone AirTouch mua Mannesmann) |
| B5 | 03-16 | Thêm e39 (thông cáo: 21 JUL 2000, 90% Lange), e26 rời bàn đầu câu 16 vì trang History ghi mua cả hãng, không nói 90%; bỏ nét giấy "21.7.2000", "Lange: 90%" |
| B6 | 03-17 | Thêm e41 (câu "The Lange family owns the remaining 10 per cent"); bỏ nét giấy "10%", "gia đình Lange" |
| B7 | 03-18/19 | Thêm e42 (Walter Lange: mua lại toà nhà năm 2000 từ thành phố Glashütte) thay nét giấy; e29 rơi ở đầu câu 19, không còn là lead-in ở câu 18; mark e29 bắt đầu sớm hơn (97,8 s, rộng 0,99 s so với từ khoá thay vì 0,35 s) |
| B8 | 03-9..03-15 | `ink_clear`, `frame` treo vào nhóm nét đã bỏ (gPat, gProd, gVod, gDeal, gFam, gBldg): gỡ; camera theo nhóm (4–7 out, 14–17 in, 18–19 out); `density` và `desk` tính lại; `refs`, `sfx` cho ảnh mới |
| B9 | plan.md / `check_plan.py` | Dựng lại bảng, Phủ ảnh (15/26 câu có ảnh rơi, 21 nét), Cờ từ JSON; checker không hiểu id `e19@2` nên báo "không có trong evidence.md": sửa checker bỏ phần `@n` khi tra evidence; `evidence.md` hàng e29 thiếu một cột (gộp "đúng vật?" với ghi chú), tách lại |

Đo lề nét mực (ước lượng theo ký tự, keyword − start): rộng nhất có thể 0,35–1,0 s; hai nét sát: 03-3 (0,35 s, vì ảnh rơi ở đầu câu) và 03-14 nét đầu (0,34 s, vì ảnh rơi ở đầu câu). Cần căn từ trước khi render. Nét cuối chương: 03-26 kết thúc trong câu, không chạy quá `TAIL`.

## C. Thiếu cho người dựng

- **C1.** Chỉ nét trên ảnh `ảnh` (câu 4, 6, 7) có `box`; nét `chữ` chỉ có `target`, builder phải tự tìm chữ trên ảnh (e25, e38, e39, e41, e42 ngắt nhiều dòng). Cần word/line box khi căn từ.
- **C2.** Audio chưa khớp (xem dưới); `start`/`dur` của mọi câu là của audio cũ.

## Đã thêm evidence (checker `check_evidence.py` thoát 0, 42 ảnh)

e37 (c26), e38 (c28), e39, e40 (c32), e41 (c41, c32), e42 (c36); mức `trung bình`, đọc được ở 9:16 `có`. Thông cáo Richemont chụp từ bản lưu của trang không chạy script (chữ nguyên văn, phông mặc định thay phông của trang): nếu anh muốn đúng phông, phải chụp tay. Không có nguồn cho: giấy tờ bằng sáng chế 1992 (e38 là lời hãng, không phải giấy tờ), ảnh Vodafone, ảnh IWC/Jaeger-LeCoultre riêng cho câu 16, ảnh chứng minh e03 là toà nhà ấy.

## Chưa kiểm

Không nghe audio (không biết câu 1 và câu 9 nghe thế nào, và `s_001.txt` chỉ có tới "A."); chưa chạy căn từ; không mở lại research gốc ngoài các hàng claim c10, c19, c26, c28, c32, c36, c41; ảnh e12, e13, e14, e07, e17, e03 chỉ xem qua evidence.md (e10 mở thật). Không kiểm splitter `render_voice.py` (nguyên nhân câu 1 tách); không render thử.

## Tình trạng sau khi sửa

Chủ kênh trả lời 2026-12-18: "đồng ý hết đề xuất".

| Mục | Quyết định | Đã làm |
|---|---|---|
| A1 trace | căn lại | `script-trace.md` còn 26 hàng (dòng.câu theo script), giữ claim và kind, thêm e37–e42, bỏ e14; cột `trace_row` trong JSON đổi theo |
| A2 e07 | bỏ nét khoanh | câu 4 không còn mark; ref e07 ghi "chú thích của hãng: Blümlein, 24.10.1994"; bỏ tiếng bút của nét đó |
| A3 e03 | giữ ảnh + nhãn | không đổi |
| A4 rủi ro cao | chấp nhận e07, e10; bỏ e14 | e14 ra khỏi câu 6 (còn e12, e13, `dx` ±180); còn e12, e13 chưa có quyết định riêng (đề xuất ban đầu để mở) |
| A5 lời hứa ch.2 | thêm vế vào câu 17 | câu 17 thành "…do gia đình Lange giữ: đó là đáp án cho câu hỏi đa số là bao nhiêu." (một câu, vẫn 26 câu); `script.vi.txt`, trace, JSON `vi` đã đổi; `audio.stale` 03-17 và `timing_note`. **Cần render lại `s_018.mp3`** |
| A6 phần kết | giữ bàn trống | không đổi |
| B1–B9 | đã sửa | xem trên |

`check_plan.py` còn đúng một lỗi: 27 `s_*.mp3` cho 26 câu (render lại câu 1 thành một file). Việc render lại: `s_001`+`s_002`, `s_010` (câu 9), `s_018` (câu 17); sau đó ghép `voice.mp3` và căn từ. Mọi thời điểm từ câu 1 trở đi là của audio cũ; `keyword_est` của nét e41 (câu 17) tính theo audio cũ.
