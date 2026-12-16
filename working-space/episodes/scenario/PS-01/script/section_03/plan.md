# PS-01 — chương 03 — Ai làm ra chiếc Swatch? — kế hoạch dựng (video plan)

> Trạng thái: **ĐÃ DUYỆT bởi chủ kênh (G-gate), 2026-12-16**. Agent lập: Claude (Sonnet 5.5); review do agent khác làm (R11.1). Không đổi chữ kịch bản. **Viết lại hoàn toàn ngày 2026-12-16**: bản kế hoạch trước (23 câu) lập cho kịch bản cũ; `script.vi.txt` hiện có 11 dòng / **29 câu**.
> **Đã có `voice-parts/` và `voice.mp3` (2026-12-16)**: thời điểm câu đo thật (`ffprobe` `s_NNN.mp3` + gap 0,522 s; tổng 137,03 s, `voice.mp3` 137,05 s). Thời điểm từ khoá trong câu vẫn ước lượng theo tỉ lệ ký tự; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, phải căn lại bằng `tools/align`.
> **Review 2026-12-16** (`evaluation/plan_review.md`): đổi ảnh ở 03-7 (e46), 03-8 (e35), 03-13 (e34), 03-14 (e46 thay e39), 03-15 (e39 + e34), bỏ e03 ở 03-11; cắt lại đoạn dựng. Đã làm tiếp: viết lại trace; thu thêm e58 (DHS), e59, e60 (SRF 2013); thêm vế ETA ở 03-26; gỡ vế nhãn ở 03-1, 03-10 (rule R12.7 mới: nhãn chỉ trên hình). `s_026` chờ render.
> **Trace lệch kịch bản (chủ kênh đã đồng ý viết lại)**: `script-trace.md` có 25 hàng (10 dòng, bản cũ), kịch bản có 29 câu. Mỗi câu căn với hàng trace theo nội dung (`trace_match`: `exact`, `shared-row` = hai câu dùng chung một hàng, `none` = chưa có hàng). Chi tiết ở Cần người xem 1.

## Chương 03 — Ai làm ra chiếc Swatch?

**Nhịp:** lời hãng ("tia lửa", chiến lược Hayek) đối lại SRF (Mock và Müller ở ETA phát minh; Hayek cùng Thomke tung ra); quay lại lúc hai nhóm sụt nặng và hợp nhất, Hayek mới là cố vấn ngân hàng; Swatch tung ra 1983 (Donzé, SRF) hay 1982 (DHS), quartz vỏ nhựa 51 linh kiện ở ETA; ý tưởng của Mock và Müller, Thomke nhận; Hayek mua đa số 1985, ghế chủ tịch 1986 (trang hãng: 1985); Donzé gọi là "huyền thoại Swatch"; câu hỏi ghi công, ý kiến "theo mình" và câu hỏi giả định gửi người xem; câu treo sang chương 4 (Swatch chiếm bao nhiêu).
**Cảm xúc:** serious → curious → steady → clear (hai lần) → steady (kể mốc) → curious (hỏi người xem) → steady (ý kiến) → curious (treo). Bàn thưa ở đầu (e06), giữ 2 ảnh khi chuyển sang trang tài liệu SRF và Donzé (03-7…03-9), vừa ở phần Thomke (tối đa 3 ảnh), thưa khi sang năm 1985–1986, rồi dọn sạch cho phần câu hỏi và ý kiến (chỉ mực trên giấy).

29 câu (tách như `render_voice.py`, bỏ tiền tố `Narrator: [tag]`). Tổng **137.03 s** (đo thật). Ba đoạn dựng (30–60 s, cắt ở ranh giới câu, không mở bằng đại từ): 03-1…03-10 (0.0–50.17 s); 03-11…03-18 (50.69–89.57 s); 03-19…03-29 (90.1–137.03 s).

**Quy ước bàn:** như chương 01 và 02. Mỗi câu trong JSON có `lands` (ảnh rơi), `clear` (ảnh rời bàn, `how: fade`, đầu câu), `desk`, `focus` (ảnh sắc nét, R6), `sfx` `{sound, at}` (chỉ `paper`, `pen` cho nét trên ảnh, `tick`; tiếng bút cho nét vẽ trên giấy do bước render thêm cùng lúc viết toạ độ nét), và mỗi nét có `gloss` (nghĩa tiếng Việt, vì e34, e35, e39 là tiếng Pháp). `density`: ≤2 thưa, 3–4 vừa, 5–6 đầy. Nhóm mực trên giấy khai ở `ink_plan`; toạ độ và thời điểm từng nét do bước render viết (`doodles.py`).
Ảnh đồng hồ nhỏ (e05, e03) ≤ ~440 px rộng, đặt cạnh nhau, không che nhau (R6.1.6); e05 là ảnh dọc 952×1520, đừng zoom sát.
Nét mực: 13 (13 đen, 0 đỏ trên ảnh). Mọi nét có `target` là chữ đã mở và đọc được trên ảnh (e07, e59, e46, e35, e58, e05, e60, e34, e39). Nét đỏ chỉ có trên giấy (xem bảng nhóm mực), ở phần câu hỏi và ý kiến; các câu `opinion` không có ảnh để pick nên không có nét đỏ trên ảnh.

| câu | thời điểm (s, ước) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ (đầu tiên; đủ ở mục Cờ) |
|---|---|---|---|---|---|---|
| 03-1 | 0.00 | Hãng Swatch gọi chiếc đồng hồ nhựa của họ là tia lửa cho đà đi lên … | e06 @0.00s | giấy gSpark: "tia lửa của ngành" (đen) + "theo hãng" (đỏ, lời rào đón) | thưa · 1 / hold | e06 là ảnh 2020 của một chiếc Swatch có ô ngày, nhãn tay "minh hoạ" hiện cùng lúc ảnh rơi… |
| 03-2 | 5.43 | Họ gắn nó với chiến lược của ông Hayek. | — | giấy gSpark: mũi tên "Swatch → chiến lược Hayek" (đen), kèm "lời hãng" (đỏ) | thưa · 1 / ink | thiếu ảnh: lời hãng, không có trang nào của hãng trong evidence.md; giấy mực thay chỗ, ản… |
| 03-3 | 8.30 | Nhưng theo đài SRF, tên người phát minh nằm ở chỗ khác: hai kỹ sư ở… | e07 @8.30s, e59 @9.04s | black: circle chữ ETA: ba hình tròn cam xếp dọc ở mép phải ản… @12.02s / black: underline chữ "Elmar Mock und Jacques Müller beim damalig… @14.78s / giấy gTeam: "Mock + Müller" (đen, gạch dưới hai tên) + "theo SRF" (đỏ, lời rào đón), vẽ lúc đọc tên h… | thưa · 2 (dọn e06) / in | nhãn tay "ảnh 2009, không phải xưởng 1983" cho e07, hiện cùng lúc ảnh rơi (evidence.md: ả… |
| 03-4 | 17.18 | Còn người tung nó ra năm một chín tám ba, cũng theo SRF, là Hayek c… | — | giấy gTeam: "Mock + Müller" ≠ "Hayek + Thomke" (đen, quan hệ A ≠ B), "tung ra 1983" (đen) | thưa · 2 / ink | thiếu ảnh: câu nêu Hayek và Thomke tung ra; trace 2.2 không có ảnh. e41 (Thomke 1994) chỉ… |
| 03-5 | 24.87 | Vậy ai làm ra chiếc Swatch? | — | — | thưa · 2 / hold | câu chuyển ngắn (~1,5 s), không nét |
| 03-6 | 26.89 | Mình quay lại lúc ấy. | — | — | thưa · 2 / hold | lệch số câu: câu mới ("Mình quay lại lúc ấy."), trace chưa có hàng cho câu này (hàng 3.2 … |
| 03-7 | 28.73 | Hai tập đoàn đồng hồ lớn của Thụy Sĩ sụt nặng, rồi hợp nhất làm một… | e46 @28.73s | black: circle chữ "nur als Berater für die Banken tätig" (dòn… @35.05s / giấy gBack: "2 nhóm → 1" (đen) + "Hayek: cố vấn của ngân hàng" (đen) + "theo SRF" (đỏ, lời rào đón) | thưa · 1 (dọn e07, e59) / in | e46 tiếng Đức: nét kèm gloss; ảnh chỉ chứng minh "ngân hàng dùng Hayek làm cố vấn" (evide… |
| 03-8 | 37.21 | Theo Donzé, chiếc Swatch được tung ra năm một chín tám ba. | e35 @37.21s | black: underline chữ "est lancée sur le marché en / 1983" (cuối … @39.01s / giấy gYears: mốc "1983" (đen) ghi "Donzé" | thưa · 2 / in | e35 tiếng Pháp: nét kèm gloss |
| 03-9 | 40.79 | Riêng Từ điển Lịch sử Thụy Sĩ ghi một chín tám hai. | e58 @40.79s | black: underline chữ "Lancée en 1982 (Eta)" (dòng 2 của ảnh: "Wa… @42.27s / giấy gYears: mốc "1982" (đen) ghi "Từ điển Lịch sử Thụy Sĩ", dấu ≠ giữa 1983 và 1982 | vừa · 3 / in | e58 tiếng Pháp: nét kèm gloss; DHS ghi 1982, e35 (1983) vẫn trên bàn, mực giấy vẽ dấu ≠ |
| 03-10 | 44.08 | Nó là một chiếc đồng hồ quartz vỏ nhựa, chỉ có năm mươi mốt linh ki… | e05 @44.08s | black: circle chữ "swatch QUARTZ" trên mặt số (giữa mặt số, p… @44.88s / giấy gQuartz: "vỏ nhựa · 51 linh kiện" (đen); "ETA · Grenchen" (đen) | thưa · 1 (dọn e46, e35, e58) / in | e05 là `cùng mẫu` (GB101, 1983 theo chú thích Commons): nhãn tay "cùng mẫu, không phải ch… |
| 03-11 | 50.68 | Ý tưởng, theo một cuốn sách viết về vụ hợp nhất hai tập đoàn, là củ… | — | giấy gIdea: "Mock + Müller → ý tưởng" (đen) + "theo sách 2016" (đỏ, lời rào đón) | thưa · 1 / hold | e03 bỏ (chủ kênh quyết 2026-12-16): ảnh tám đồng hồ không ghi Swatch, đọc ra thành nguyên… |
| 03-12 | 56.71 | Ông Thomke, sếp của hai người, nhận ý tưởng ấy. | e41 @56.71s, e60 @57.57s | black: underline chữ "sagte Thomke Ja und förderte die beiden Tü… @58.53s / giấy gChain: "Mock + Müller → Thomke" (đen), mũi tên "nhận ý tưởng" | vừa · 3 / in | nhãn tay "ảnh 1994, không phải thời ETA" nên hiện cùng lúc ảnh rơi (evidence.md: ảnh 1994… |
| 03-13 | 60.49 | Từ năm một chín tám ba, ông phụ trách sản xuất đồng hồ của tập đoàn… | e34 @60.49s | black: circle chữ "Ernest Thomke pour la production de montre… @61.89s / giấy gChain: "từ 1983" + "phụ trách sản xuất đồng hồ" (đen) nối tiếp mũi tên từ Thomke | vừa · 4 / in | e34 tiếng Pháp, tên viết "Ernest Thomke" (Donzé; lời nói Ernst): nét kèm gloss; ảnh chứng… |
| 03-14 | 64.97 | Hai năm sau, năm một chín tám lăm, Hayek cùng một nhóm nhà đầu tư m… | e46 @64.97s | black: underline chữ "Im Jahr 1985 übernahm er mit / anderen Inv… @65.77s | thưa · 2 (dọn e05, e41, e60) / in | e46 tiếng Đức: nét kèm gloss; ảnh chứng minh đúng "cùng các nhà đầu tư khác nắm đa số" (c… |
| 03-15 | 70.28 | Đa số nguồn ghi ông lên làm chủ tịch năm một chín tám sáu. | e39 @70.28s | black: link nối chữ "Hayek en prend la / présidence en 1986… @72.06s | thưa · 2 (dọn e46) / in | e34, e39 tiếng Pháp, tên viết "Ernest Thomke" (Donzé): nét kèm gloss; e34 đã rơi ở 03-13,… |
| 03-16 | 73.85 | Riêng trang lịch sử của hãng ghi ông lên điều hành từ một chín tám … | — | giấy gYear: "đa số nguồn: 1986" ≠ "trang hãng: 1985" (đen, A ≠ B), "hãng" gạch riêng | thưa · 2 / ink | thiếu ảnh: trang lịch sử của hãng (timeline [7]) không có trong evidence.md; nét chỉ trên… |
| 03-17 | 77.78 | Sử gia Pierre-Yves Donzé có hẳn một cái tên cho câu chuyện này: huy… | e35 @77.78s | black: circle "La « légende de la Swatch »" ở dòng 5 của đoạn… @81.24s | thưa · 1 (dọn e39, e34) / in | e35 tiếng Pháp: nét kèm gloss "huyền thoại Swatch" |
| 03-18 | 82.70 | Nghĩa là chuyện được kể đi kể lại: Hayek tung ra một chiếc đồng hồ … | — | black: underline "le lancement par Hayek d'une montre à quartz b… @85.54s / black: underline "patrons horlogers traditionnels n'avaient pas … @87.40s | thưa · 1 / in | e35 tiếng Pháp: hai nét kèm gloss |
| 03-19 | 90.09 | Đến đây mình muốn hỏi bạn một chuyện. | — | — | thưa · 0 (dọn e35) / hold | dọn bàn đầu câu để vẽ câu hỏi; câu chuyển ngắn (~2,1 s), không nét |
| 03-20 | 92.51 | Công của chiếc Swatch thuộc về ai? | — | giấy gQ: "công của Swatch → ?" (đỏ, câu hỏi gửi người xem) | thưa · 0 / ink | ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 4), không phải nhận định; không … |
| 03-21 | 94.69 | Về Mock và Müller dưới quyền Thomke, hay về chiến lược Hayek như hã… | — | giấy gQ: hai cột: "Mock + Müller (dưới Thomke)" và "chiến lược Hayek (theo hãng)" (đỏ vì câu hỏi g… | thưa · 0 / ink | ý kiến thiếu "theo mình": câu hỏi gửi người xem, không phải nhận định; "như hãng kể" là n… |
| 03-22 | 99.50 | Theo mình, người làm ra chiếc đồng hồ nên được ghi tên trước. | — | giấy gCredit: khoanh tên "Mock + Müller" và viết "ghi tên trước" (đỏ, ý kiến "theo mình") | thưa · 0 / ink |  |
| 03-23 | 103.15 | Khi nghe một chiến lược thành công, nên hỏi thêm: ai thật sự làm ra… | — | giấy gCredit: hai câu hỏi "ai làm ra sản phẩm?" và "ai cho nó chỗ ra đời?" (đỏ) | thưa · 0 / ink | lệch số câu: câu mới, trace chưa có hàng cho câu này |
| 03-24 | 109.85 | Còn Hayek góp gì cho chính chiếc đồng hồ ấy, mình chưa thấy tài liệ… | — | giấy gCredit: "Hayek góp gì cho chiếc đồng hồ?" → "chưa rõ" (đỏ, giới hạn tư liệu) | thưa · 0 / ink | ý kiến thiếu "theo mình": câu nói "mình chưa thấy tài liệu độc lập nào nói rõ": lời của n… |
| 03-25 | 115.17 | Hãng nhận công về cho ông, còn SRF chỉ ghi ông cùng Thomke tung nó … | — | giấy gCredit2: "hãng: công → Hayek" ≠ "SRF: Hayek + Thomke tung ra" (đen, A ≠ B) | thưa · 0 / ink | thiếu ảnh: trace 9.3 gán e05 (cùng mẫu) và e06 (minh hoạ), nhưng câu nói về việc ghi công… |
| 03-26 | 120.15 | Một câu hỏi giả định: nếu ngân hàng không hợp nhất nhóm Omega và nh… | — | giấy gIf: "giả định: không hợp nhất → có xưởng cho Mock + Müller?" (đỏ, nhãn giả định) | thưa · 0 / ink | ý kiến thiếu "theo mình": câu hỏi giả định gửi người xem (R5 loại 4); nhãn "giả định" trê… |
| 03-27 | 129.60 | Bạn thì sao? | — | — | thưa · 0 / hold | ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 5), ngắn (~0,7 s), không nét |
| 03-28 | 130.95 | Vậy Swatch thật sự chiếm bao nhiêu trong doanh thu của cả tập đoàn? | — | giấy gNext: "Swatch: chiếm bao nhiêu % doanh thu?" (đỏ, câu hỏi gửi người xem, không số) | thưa · 0 / ink | câu treo sang chương sau; chữ vẽ chỉ có từ khoá, không có số |
| 03-29 | 134.59 | Có con số, và nó làm mình bất ngờ. | — | giấy gNext: dấu "!" (đỏ, cảm xúc của người kể) | thưa · 0 / ink | ý kiến thiếu "theo mình": "làm mình bất ngờ" là cảm nhận người kể (trace 10.2); lời không… |

### Nhóm mực trên giấy (R6.1)

| câu | nhóm | vẽ gì | màu |
|---|---|---|---|
| 03-1 | gSpark | "tia lửa của ngành" (đen) + "theo hãng" (đỏ, lời rào đón) | đen + đỏ |
| 03-2 | gSpark | mũi tên "Swatch → chiến lược Hayek" (đen), kèm "lời hãng" (đỏ) | đen + đỏ |
| 03-3 | gTeam | "Mock + Müller" (đen, gạch dưới hai tên) + "theo SRF" (đỏ, lời rào đón), vẽ lúc đọc tên hai kỹ sư | đen + đỏ |
| 03-4 | gTeam | "Mock + Müller" ≠ "Hayek + Thomke" (đen, quan hệ A ≠ B), "tung ra 1983" (đen) | đen |
| 03-7 | gBack | "2 nhóm → 1" (đen) + "Hayek: cố vấn của ngân hàng" (đen) + "theo SRF" (đỏ, lời rào đón) | đen + đỏ |
| 03-8 | gYears | mốc "1983" (đen) ghi "Donzé" | đen |
| 03-9 | gYears | mốc "1982" (đen) ghi "Từ điển Lịch sử Thụy Sĩ", dấu ≠ giữa 1983 và 1982 | đen |
| 03-10 | gQuartz | "vỏ nhựa · 51 linh kiện" (đen); "ETA · Grenchen" (đen) | đen |
| 03-11 | gIdea | "Mock + Müller → ý tưởng" (đen) + "theo sách 2016" (đỏ, lời rào đón) | đen + đỏ |
| 03-12 | gChain | "Mock + Müller → Thomke" (đen), mũi tên "nhận ý tưởng" | đen |
| 03-13 | gChain | "từ 1983" + "phụ trách sản xuất đồng hồ" (đen) nối tiếp mũi tên từ Thomke | đen |
| 03-16 | gYear | "đa số nguồn: 1986" ≠ "trang hãng: 1985" (đen, A ≠ B), "hãng" gạch riêng | đen |
| 03-20 | gQ | "công của Swatch → ?" (đỏ, câu hỏi gửi người xem) | đỏ |
| 03-21 | gQ | hai cột: "Mock + Müller (dưới Thomke)" và "chiến lược Hayek (theo hãng)" (đỏ vì câu hỏi gửi người xem), dấu "?" giữa (đỏ) | đỏ |
| 03-22 | gCredit | khoanh tên "Mock + Müller" và viết "ghi tên trước" (đỏ, ý kiến "theo mình") | đỏ |
| 03-23 | gCredit | hai câu hỏi "ai làm ra sản phẩm?" và "ai cho nó chỗ ra đời?" (đỏ) | đỏ |
| 03-24 | gCredit | "Hayek góp gì cho chiếc đồng hồ?" → "chưa rõ" (đỏ, giới hạn tư liệu) | đỏ |
| 03-25 | gCredit2 | "hãng: công → Hayek" ≠ "SRF: Hayek + Thomke tung ra" (đen, A ≠ B) | đen |
| 03-26 | gIf | "giả định: không hợp nhất → có xưởng cho Mock + Müller?" (đỏ, nhãn giả định) | đỏ |
| 03-28 | gNext | "Swatch: chiếm bao nhiêu % doanh thu?" (đỏ, câu hỏi gửi người xem, không số) | đỏ |
| 03-29 | gNext | dấu "!" (đỏ, cảm xúc của người kể) | đỏ |

Giấy trắng dài nhất khi đang kể: không quá ~4 s (03-5 và 03-6 là câu chuyển ngắn 1,5 s và 1,2 s; 03-19 và 03-27 ~2 s và ~1 s). Hình phác: không có sơ đồ nào dựa trên số liệu; số và năm vẽ lên giấy (1983, 1982, 1985, 1986, 51) đều có trong claim của câu đó. Không vẽ đồng hồ: chỗ nào cần đồng hồ thì dùng ảnh thật e05, e06, e03.

### Phủ ảnh
- Câu có ảnh mới rơi xuống: **11/29**. Câu có ảnh của riêng mình (đang pick hoặc rơi): 12/29. Câu có ít nhất một ảnh trên bàn: 18/29.
- Chuỗi dài nhất không có ảnh riêng: **11 câu (03-19…03-29, ~47.0 s)**: phần câu hỏi, ý kiến và câu treo, bàn trống, mực đỏ trên giấy thay ảnh; chủ kênh đã quyết giữ (2026-12-16).
- Fact không có ảnh riêng: 03-2, 03-4, 03-11, 03-16, 03-25. Sau review 2026-12-16 đã có ảnh cho 03-3 (e59), 03-7 (e46), 03-8 (e35), 03-9 (e58), 03-12 (e60), 03-13 (e34).

### Cờ
- **03-1**: e06 là ảnh 2020 của một chiếc Swatch có ô ngày, nhãn tay "minh hoạ" hiện cùng lúc ảnh rơi; lời không nói nhãn (R12.7 sửa 2026-12-16: nhãn chỉ nằm trên hình)
- **03-1**: trace 1.1 ghi evidence e35 (trang Donzé về "huyền thoại"), nhưng e35 chứng minh c23, không chứng minh "hãng gọi là tia lửa" (c21): kế hoạch không rơi e35 ở câu này, rơi ở 03-17
- **03-2**: thiếu ảnh: lời hãng, không có trang nào của hãng trong evidence.md; giấy mực thay chỗ, ảnh vẫn là e06 đang trên bàn
- **03-3**: nhãn tay "ảnh 2009, không phải xưởng 1983" cho e07, hiện cùng lúc ảnh rơi (evidence.md: ảnh 2009)
- **03-3**: e59 tiếng Đức (SRF 2013, thân bài): nét kèm gloss; chứng minh Mock và Müller làm ở ETA, không có chữ "Erfinder" (chú thích ảnh c44 không có trong crop); e59 rơi sau e07 khoảng 0,7 s; rủi ro trung bình (R9)
- **03-3**: e07 là nhà máy ETA Grenchen: ảnh không nói "xưởng làm bộ máy" hay hai kỹ sư; nét chỉ khoanh chữ ETA
- **03-3**: mô tả ETA "xưởng làm bộ máy" truy gián tiếp tới c13, c41 (trace 2.1, script-check)
- **03-3**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-4**: thiếu ảnh: câu nêu Hayek và Thomke tung ra; trace 2.2 không có ảnh. e41 (Thomke 1994) chỉ được trace gán cho câu 03-12, nên chưa rơi ở đây (xem Cần người xem 3)
- **03-4**: "sếp của hai kỹ sư" lấy từ sách 2016 (c23), không phải SRF (ghi chú trace 2.2): lời đã tách "theo SRF" và phần còn lại, chủ kênh nghe lại
- **03-5**: câu chuyển ngắn (~1,5 s), không nét
- **03-6**: lệch số câu: câu mới ("Mình quay lại lúc ấy."), trace chưa có hàng cho câu này (hàng 3.2 của trace là câu Interlaken đã bỏ); câu chuyển ngắn (~1,2 s), không nét
- **03-7**: e46 tiếng Đức: nét kèm gloss; ảnh chỉ chứng minh "ngân hàng dùng Hayek làm cố vấn" (evidence.md), không nói "giao phân tích"; e46 theo trace gán sau chỉnh trace (chủ kênh đồng ý 2026-12-16)
- **03-7**: Hayek "cố vấn của các ngân hàng" (SRF) khác Donzé "cố vấn hội đồng quản trị": lời đã dẫn "theo SRF", giữ
- **03-7**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-8**: e35 tiếng Pháp: nét kèm gloss
- **03-8**: trace 4.1 gộp hai câu 03-8 và 03-9 (năm 1983 theo Donzé, 1982 theo DHS)
- **03-8**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-9**: e58 tiếng Pháp: nét kèm gloss; DHS ghi 1982, e35 (1983) vẫn trên bàn, mực giấy vẽ dấu ≠
- **03-9**: kể mâu thuẫn năm, không dùng "ra đời" (trace 4.1)
- **03-9**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-10**: e05 là `cùng mẫu` (GB101, 1983 theo chú thích Commons): nhãn tay "cùng mẫu, không phải chiếc trong vụ này" hiện cùng lúc ảnh rơi; lời không nói nhãn (R12.7 sửa 2026-12-16)
- **03-10**: e05 không in năm 1983 trên mặt: nét chỉ khoanh chữ "swatch QUARTZ", không khoanh năm
- **03-10**: ảnh e05 952×1520: đừng zoom sát
- **03-10**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-10**: trace 4.2 cũng có e07 và e06: cả hai đã dọn trước câu này (e06 ở 03-7, e07 ở 03-8)
- **03-11**: e03 bỏ (chủ kênh quyết 2026-12-16): ảnh tám đồng hồ không ghi Swatch, đọc ra thành nguyên mẫu của Mock và Müller, nói nhiều hơn câu
- **03-11**: nguồn tranh cãi: sách 2016 về vụ hợp nhất; câu chỉ có mực giấy; e05 vẫn trên bàn, trace 5.1 có e03 và e04: không dùng cả hai (R2)
- **03-12**: nhãn tay "ảnh 1994, không phải thời ETA" nên hiện cùng lúc ảnh rơi (evidence.md: ảnh 1994 tại St. Gallen, tên người chỉ có ở chú thích Commons)
- **03-12**: không nói lúc nào Thomke nhận ý tưởng, không nói "đẩy vào sản xuất" (trace 5.2); nét chỉ trên giấy
- **03-12**: e60 tiếng Đức (SRF 2013): nét kèm gloss; chỉ nói Thomke nói Có và hỗ trợ, không nói "nhận ý tưởng" nguyên văn, không nói năm; rơi sau e41 khoảng 0,7 s; rủi ro trung bình (R9)
- **03-12**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-13**: e34 tiếng Pháp, tên viết "Ernest Thomke" (Donzé; lời nói Ernst): nét kèm gloss; ảnh chứng minh c18 (evidence.md), không nói "từ năm 1983" ngay ở dòng khoanh: năm 1983 chỉ có trong lời (c18 theo Donzé)
- **03-13**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-14**: e46 tiếng Đức: nét kèm gloss; ảnh chứng minh đúng "cùng các nhà đầu tư khác nắm đa số" (c32); thay e39 (e39 không nói nhà đầu tư), chủ kênh chọn 2026-12-16
- **03-14**: ảnh e46 là trang SRF chụp 2026-12-15, mức rủi ro trung bình (R9)
- **03-14**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-15**: e34, e39 tiếng Pháp, tên viết "Ernest Thomke" (Donzé): nét kèm gloss; e34 đã rơi ở 03-13, e39 rơi ở câu này
- **03-15**: ảnh e39 là laudatio 1996, mức rủi ro trung bình (R9); đa số nguồn ghi 1986: hai nguồn trên bàn, các nguồn còn lại (DHS, Reuters, trang người sáng lập) không có ảnh trong evidence.md
- **03-15**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-16**: thiếu ảnh: trang lịch sử của hãng (timeline [7]) không có trong evidence.md; nét chỉ trên giấy, e34 và e39 vẫn trên bàn (chưa dọn vì hai năm cần đối chiếu)
- **03-16**: trace 6.2 gộp hai câu 03-15 và 03-16
- **03-17**: e35 tiếng Pháp: nét kèm gloss "huyền thoại Swatch"
- **03-17**: khoảnh khắc then chốt của chương (cái tên của Donzé): tick duy nhất
- **03-17**: đúng chữ Donzé (légende); ảnh không nói chuyện đó sai (trace 7.1)
- **03-17**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-18**: e35 tiếng Pháp: hai nét kèm gloss
- **03-18**: vế "các chủ hãng cũ không tin" nằm đúng trên e35 ("les patrons horlogers traditionnels n'avaient pas cru"); script-check 7.2 báo "không có claim id" nhưng ảnh này đóng khoảng trống, chỉ thiếu dòng claim trong research
- **03-18**: trace 7.1 gộp hai câu 03-17 và 03-18
- **03-18**: ước lượng thời điểm từ khoá: câu đã đo, từ khoá chưa căn; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, căn lại bằng tools/align sau khi có giọng
- **03-19**: dọn bàn đầu câu để vẽ câu hỏi; câu chuyển ngắn (~2,1 s), không nét
- **03-20**: ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 4), không phải nhận định; không cần
- **03-21**: ý kiến thiếu "theo mình": câu hỏi gửi người xem, không phải nhận định; "như hãng kể" là nhãn theo hãng
- **03-23**: lệch số câu: câu mới, trace chưa có hàng cho câu này
- **03-23**: ý kiến thiếu "theo mình": câu tiếp ngay sau 03-22 ("Theo mình…") nên ý kiến vẫn trong cùng nhịp; nếu muốn chắc thì thêm "theo mình" (chủ kênh quyết)
- **03-24**: ý kiến thiếu "theo mình": câu nói "mình chưa thấy tài liệu độc lập nào nói rõ": lời của người kể về việc tìm tư liệu (trace 9.2), không cần thêm
- **03-25**: thiếu ảnh: trace 9.3 gán e05 (cùng mẫu) và e06 (minh hoạ), nhưng câu nói về việc ghi công, không về chiếc đồng hồ; rơi ảnh đồng hồ ở đây chỉ để cho có hình (R2) và lời không nói "cùng mẫu" (R12.7): kế hoạch không rơi, chủ kênh quyết (Cần người xem 4)
- **03-26**: ý kiến thiếu "theo mình": câu hỏi giả định gửi người xem (R5 loại 4); nhãn "giả định" trên giấy
- **03-26**: vế "mà ETA lúc đó thuộc nhóm Longines" (chủ kênh muốn nói rõ; hai nhóm gọi như chương 1, 2: nhóm Omega, nhóm Longines): "ETA thuộc nhóm Longines (ASUAG)" chưa có claim id trong research (c13, c41 chỉ nói sản xuất máy được gom về ETA); cần thêm claim + nguồn trước G1; s_026.mp3 phải render lại
- **03-27**: ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 5), ngắn (~0,7 s), không nét
- **03-28**: câu treo sang chương sau; chữ vẽ chỉ có từ khoá, không có số
- **03-29**: ý kiến thiếu "theo mình": "làm mình bất ngờ" là cảm nhận người kể (trace 10.2); lời không nói con số, con số 16% của c24 thuộc chương sau kèm giới hạn mục hải quan
- **toàn chương**: thời điểm câu đo thật từ `voice-parts/` (tổng 137,03 s, `voice.mp3` 137,05 s, lệch 0,02 s); thời điểm từ khoá vẫn là ước lượng, cần `tools/align` trước khi dựng.
- **toàn chương**: `script-trace.md` đã viết lại theo 29 câu (2026-12-16); 19 file `s_NNN.txt` khác chữ kịch bản vì phiên âm tên riêng cho TTS (Xoách, Hai-éc…): không phải lệch câu.

### Cần người xem
Đã quyết 2026-12-16: viết lại trace; sắp ảnh lại 03-7, 03-8, 03-13, 03-14, 03-15; bỏ e03; nhãn minh hoạ / cùng mẫu chỉ nằm trên hình (R12.7 sửa); thêm vế ETA ở 03-26; giữ phần cuối chương chỉ mực trên giấy; cho skill tự thu ảnh.
1. **03-26: "ETA thuộc nhóm Longines (ASUAG)"** chưa có claim id trong research (c13, c41 chỉ nói sản xuất máy được gom về ETA). Cần thêm claim và nguồn (người giữ research) trước G1; chữ trong câu đã đúng với cách gọi ở chương 1 và 2.
2. **Giọng**: đã gen xong (2026-12-16), thời điểm câu đã đo; còn căn từ.
3. **03-4, 03-16, 03-25**: vẫn chưa có ảnh trang. Chú thích "Hayek und Thomke lancierten 1983" của SRF nằm trong loạt ảnh (không chụp được); trang Swatch Group chụp được nhưng chữ mờ và hộp cookie che mục 1985, nên không lưu.
4. **"Các chủ hãng cũ không tin" (03-18)**: e35 có đúng chữ này; script-check báo chưa có claim id, nên thêm claim vào research.
5. **Chưa chiếu 9:16 thật**: các ảnh trang ghi `có` nhưng chưa chiếu lên điện thoại (R4.4). Rủi ro bản quyền: e34, e35, e39, e46, e59, e60 trung bình (R9), không tấm nào cao.

### Còn mở
Căn từ (`tools/align`) để có thời điểm từ khoá thật; toạ độ nét (`box`) và nhóm mực (render, `doodles.py`); `script.en.txt`; claim "ETA thuộc nhóm Longines" trong research; ảnh cho 03-4, 03-16, 03-25. Kế hoạch đã duyệt; người build là bước kế tiếp.
