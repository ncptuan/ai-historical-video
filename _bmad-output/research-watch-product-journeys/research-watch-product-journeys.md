# Research: hành trình ra sản phẩm của 30 hãng đồng hồ

> Tạo: 2026-12-18. Mục đích: làm nguyên liệu cho `phrase_02_planning.md` (chuỗi "Hành trình sản phẩm").
> Cách làm: 6 subagent Haiku mở trang thật (WebFetch) và đối chiếu từng mốc. Chỉ mốc nào có trang đã mở và trích được mới ghi là đã kiểm. Mốc chỉ thấy trong kết quả tìm kiếm, hoặc trang trả 403/404/rỗng, ghi là **chưa kiểm**.
> Không mốc nào được sửa bằng trí nhớ. Chỗ lệch giữa các nguồn được giữ nguyên để chủ kênh quyết (R3, R12.8).
> Nhãn: `chắc chắn` (≥1 nguồn độc lập mở được) · `theo hãng` (chỉ trang hãng) · `tranh cãi` (nguồn lệch) · `chưa kiểm chứng`.
> Wikipedia chỉ là con trỏ, không tính là nguồn độc lập. Mọi mốc dựa chủ yếu vào Wikipedia ghi `[wiki]` và cần nguồn gốc trước khi viết kịch bản.

## Câu hỏi của chủ kênh về Seiko (đối chiếu)

Chủ kênh nói "không biết chính xác thứ tự". Phần đã mở được:

| Năm | Sự kiện | Nhãn | Nguồn đã mở |
|---|---|---|---|
| 1960 | Grand Seiko đầu tiên (Cal. 3180) | theo hãng | grand-seiko.com/in-en/worldofgrandseiko/aboutgrandseiko/history |
| 1961 | King Seiko do Daini Seikosha làm, để cạnh tranh với Grand Seiko (Suwa) | chắc chắn về năm [wiki] | en.wikipedia.org/wiki/Seiko |
| 1963 | Seiko 5 (Sportsmatic 5) | [wiki] | cùng trang |
| 1967 | 44GS: GS đầu tiên của Daini Seikosha, lên dây tay, 36.000 vph; 62GS: GS tự động đầu tiên | theo hãng | trang lịch sử Grand Seiko |
| 1968 | **45GS** (không phải "45KS"); 61GS; 19GS | theo hãng | cùng trang |
| 1969 | Astron bán ngày 25/12/1969, 450.000 yên, 100 chiếc vàng bán trong một tuần | [wiki] | en.wikipedia.org/wiki/Astron_(wristwatch) |
| 1974 | Credor | [wiki] | en.wikipedia.org/wiki/Seiko |
| 2017/2019 | Grand Seiko và Credor tách khỏi các dòng khác của Seiko; câu gốc không nói năm nào cho hãng nào | tranh cãi (mơ hồ) | cùng trang |
| 2022 | King Seiko được hồi sinh hoàn toàn | [wiki] | cùng trang |

Chỗ cần sửa cách hiểu của chủ kênh:
- "Squatz" mình đọc là **Astron** (quartz đầu tiên của Seiko, 1969). Nếu chủ kênh muốn nói mẫu khác thì cho mình biết.
- "KS56, KS44, 55": trang Grand Seiko chỉ có **44GS** (1967) và **45GS** (1968). **"56KS", "45KS", "KS55" không tìm thấy ở nguồn nào đã mở.** Chưa kiểm chứng, không dùng.
- Credor không phải "tách ra" năm 1974: năm 1974 là lúc **ra mắt** như dòng sản lượng thấp. Việc tách thành thương hiệu riêng là 2017/2019 (mơ hồ).
- Chưa kiểm (không có trang đã mở): Laurel 1913, Seikosha, Seiko 6139, Spring Drive, mốc 1964 Olympic chỉ có câu "đồng hồ bấm giờ cơ của Seiko được chọn làm đồng hồ Olympic chính thức" (không nói "timekeeper" cho cả Thế vận hội).
- Astron: độ chính xác lệch (±5 giây/tháng [wiki] vs "5 giây/ngày" trong đoạn trích tìm kiếm chưa mở). Không dùng con số nào đến khi mở nguồn hãng.

## Hồ sơ từng hãng

Mỗi hãng: các mốc sản phẩm, bằng chứng thành công, cờ.

### Chuỗi sản phẩm gây khủng hoảng hoặc thắng khủng hoảng quartz
**Seiko (PS-28)** xem bảng trên. Bằng chứng thành công: chưa có số liệu bán hàng nào mở được. Cờ: không có nguồn độc lập cho cả chuỗi (trang hãng + Wikipedia).

**Hamilton (PS-39)**
- Electric 500/Ventura 1957, họp báo 3/1/1957 (Worn & Wound, gearpatrol): chắc chắn ở mức nguồn blog.
- Elvis đeo Ventura trong *Blue Hawaii* (1961): 3 nguồn đã mở.
- Pulsar: trình diễn 6/5/1970, P1 phát hành 4/1972 giá 2.100 USD [wiki]; Computer History Museum ghi 1970, Hamilton Pulsar Division. "First LED" lệch: nên nói "đồng hồ điện tử kỹ thuật số thương mại đầu tiên".
- Cờ: sản lượng Electric lệch (≈350.000 trong 12 năm vs 42.000 năm 1957, snippet); mốc SSIH mua Hamilton lệch 1971 vs 1974 ngay trong Wikipedia.

**Bulova Accutron (PS-40)**
- Bán từ 10/1960, Max Hetzel, âm thoa 360 Hz, "bảo đảm" 1 phút/tháng (đó là cam kết, không phải đo thực) [wiki, Royal Museums Greenwich].
- Dave Scott đeo Bulova ở Apollo 15 sau khi kính Omega bung ra; chiếc bay lên bán 1,625 triệu USD (CollectSpace). Lệch: lần đi bộ thứ hai hay thứ ba (chưa kiểm).
- **Chưa tìm được** nguồn cho "Accutron trong thiết bị NASA".
- Citizen mua 2008: ngày lệch (10/1/2008 vs cuối 2007) trong Wikipedia, giá 250 triệu USD.

**Girard-Perregaux (PS-55)**
- Cal. 350 quartz 1971 (chỉ blog đại lý: 1916 Company). Tần số 32.768 Hz là chuẩn toàn cầu (Monochrome, Wikipedia). **"GP là hãng đầu tiên dùng 32.768 Hz": chỉ đại lý nói, chưa kiểm chứng.**
- Laureato 1975 chắc chắn. Hồi sinh: Wikipedia ghi cả 1995, 2016, 2017.
- Chưa có số liệu bán.

**Casio G-Shock (PS-29)**
- Ra mắt 4/1983, kỹ sư Kikuo Ibe, "triple 10" [wiki]; 100 triệu chiếc ngày 1/9/2017 (Wikipedia ghi theo Casio, chưa mở trang Casio). 19 triệu đến 1998.
- Chưa kiểm: F-91W 1989, Casiotron "đầu tiên". Casio 14-A (1957) [wiki].
- Xem PS-08 (G-Shock: 200 mẫu rơi từ tầng 3) để tránh trùng.

**Citizen (PS-30)**: Parawater 1959, Crystron Solar Cell 1976, mua Bulova 2008 [wiki]. Eco-Drive "giữa thập niên 1990" (không có năm), Parashock 1956 không tìm thấy. Yếu.

### Hàng xa xỉ thể thao thép
**Audemars Piguet Royal Oak (PS-34)**
- 5402 ra 1972, Genta, "đồng hồ thép đắt nhất thế giới" (AP Chronicles, Sotheby's).
- **Giá lệch:** Sotheby's 3.650 CHF; AP archive 3.300 CHF; một nguồn sưu tầm (snippet) 3.750.
- **Bán chậm hay nhanh:** Sotheby's "lô 1.000 chiếc đầu mất 3 năm để bán"; AP "490 chiếc bán ngay năm 1972, kỷ lục của AP"; Wikipedia: 99% bán trước 1988. Ba câu này chưa khớp.
- Offshore 1993 [wiki].

**Patek Philippe (PS-33)**
- Gia đình Stern mua 1932, Calatrava ref. 96 ra 1932. Nautilus 1976 do Genta (Sotheby's, Phillips; truyền thuyết phác thảo ở bàn ăn "supposedly", Phillips). Aquanaut 1997 (Sotheby's).
- Nautilus 5711 ngừng 2021 (Gear Patrol); giá bán đầu **không tìm được** (3.100 USD chỉ có snippet).
- Supercomplication Graves: 23.237.000 CHF (≈24 triệu USD), 11/11/2014 [wiki]. Grandmaster Chime 31 triệu CHF 2019 (Sotheby's bài 2024; nhà bán lẻ/đơn vị chưa kiểm).
- Cờ: nhà thiết kế Calatrava 96 (Monochrome nói David Penney; snippet khác nói Henri Stern, chưa mở).

**Vacheron Constantin (PS-46)**: 1755; Overseas 1996 [wiki]; năm 1977 của 222 chỉ có snippet (trang hãng 403). "Lâu đời nhất liên tục" là lời hãng và bị Blancpain thách thức (snippet). Yếu.

**IWC (PS-47)**: Portugieser 325 (1939) cho hai nhà bán sỉ Bồ Đào Nha; giao đầu tiên lại đến Odessa (Monochrome); tổng 690 chiếc 1939-1981 vs 309+329 (snippet); hồi sinh 1993 (Monochrome). Ingenieur 1976/Genta, Mark XI 1948, Big Pilot 2002 chỉ từ snippet hoặc trang 403.

### Chuyện hợp tác, đổi định vị
**TAG Heuer (PS-36)**
- Carrera 1963 (Jack Heuer), Monaco 1969, McQueen trong *Le Mans* 1971 [wiki].
- Cal. 11: công bố 3/3/1969 ở New York và Geneva, Heuer-Breitling-Hamilton-Büren (Monochrome). Zenith họp báo 1/1969. Monochrome viết: "có vô số tranh cãi ai là bộ chronograph tự động đầu tiên" và không chọn bên nào. Seiko 6139 (5/1969) chỉ là bình luận độc giả, chưa kiểm.
- TAG mua đa số 1985, LVMH 1999 [wiki].

**Omega (PS-32)**
- Speedmaster 1957; NASA chọn 3/1965; Aldrin là người đầu tiên đeo đồng hồ trên Mặt Trăng; Co-Axial Daniels, Cal. 2500 năm 1999; "chính thức bấm giờ Olympic từ 1932" là lời Omega SA [wiki].
- Snoopy Award: năm không nằm trong nguồn đã mở. Seamaster 300 1957: không tìm thấy.
- Trùng PS-05 (NASA chọn Speedmaster): chọn một trong hai làm tập, hoặc PS-32 chỉ kể hành trình sản phẩm.

**Swatch (PS-42)**
- Bán ở Thuỵ Sĩ 1/3/1983, 12 mẫu 39,90–49,90 CHF; Mock, Müller, Thomke (swissinfo, Wikipedia).
- Mốc **sản xuất** (không phải bán): 10 triệu chiếc mùa thu 1985, 50 triệu 1988, 100 triệu ngày 7/4/1992 (swissinfo). Mục tiêu 1 triệu năm 1983 và 2,5 triệu năm 1984 chỉ là mục tiêu, không phải kết quả.
- MoonSwatch 26/3/2022: hàng trăm người xếp hàng ở Dubai, giới hạn một chiếc mỗi người, cuộc xô xát ở Anh (The National). Hayek: doanh số cửa hàng Omega tăng hơn 50% từ khi ra mắt (lời hãng, chưa kiểm độc lập). Không có số chiếc bán.
- Trùng một phần PS-01 (cứu SSIH–ASUAG). PS-42 chỉ kể sản phẩm.

**Breitling (PS-37)**: Navitimer: hãng nói 1952 (AOPA), Wikipedia nói 1954; Chronomat: Wikipedia 1942 (mâu thuẫn mốc 1941 của yêu cầu), Frecce Tricolori chưa mở; Schneider mua 1979; CVC mua 80% (28/4/2017, thông cáo CVC; ≈870 triệu USD [wiki]).

**Cartier (PS-35)**: Santos: Sotheby's 1904, Wikipedia cũng ghi 1911 ở một chỗ. Tank: thiết kế 1917, "giới thiệu 1918", sản xuất 1919 [wiki]. Câu chuyện xe tăng Renault là lời hãng lặp lại. Pasha 1985 chỉ trong danh sách Genta. Santos 2018 không tìm thấy.

**Tudor (PS-38)** — *cập nhật 2026-12-18:* đã đọc được PDF lịch sử do Tudor phát (media.tudorwatch.com, `T25-Tudor-History_en.pdf`, trích chữ bằng pdftotext). Theo hãng: nhãn hiệu đăng ký 1926 cho Hans Wilsdorf; Oyster Prince Submariner đầu tiên 1954; cung cấp cho Hải quân Pháp (nhà cung cấp chính thức) từ thập niên 1950 đến giữa thập niên 1980; cũng trang bị Submariner cho Hải quân Mỹ; Black Bay và Pelagos 2012. **PDF không nói gì về chuyện rút khỏi hoặc trở lại thị trường Mỹ**, nên mốc 2004/2013 vẫn chỉ có nguồn ngoài. Đây là nguồn hãng ('theo hãng'), chưa độc lập. Các ý dưới là kết quả lần kiểm đầu: nhãn hiệu 1926; Oyster Prince Submariner 1954; Hải quân Pháp từ 1956 (Outlook India), chính thức 1961; US Navy 1964 [wiki]. Rút khỏi Mỹ "đầu những năm 2000" (2004 chỉ snippet), trở lại 2013 (A Blog to Watch). Black Bay 2012 "bán chạy" (SJX 2012), không có số.

**Timex (PS-41)**: Swayze từ 1956 (Wikipedia). Tên Timex: lệch (1941 vs 1944 vs 1950). Ironman 1986. **Thị phần Mỹ lệch:** 1/3 năm 1962 (Time and Tide) vs gần một nửa cuối thập niên 1960 (Funding Universe). Không có số liệu chính phủ.

### Hãng độc lập và "thiết kế là sản phẩm"
**Richard Mille (PS-43)**: RM 001 (loạt đầu 17 chiếc, trang hãng). RM 027 Nadal: dưới 20 g gồm dây (trang hãng). **Doanh thu 2022: hơn 487 triệu CHF, 5.400 chiếc (Watchonista)**; một snippet nói Morgan Stanley 1,3 tỉ CHF, lệch ≈3 lần, chưa giải. Năm thành lập 2001 vs 1999 lệch.

**Panerai (PS-44)**: 10 mẫu thử 1936 cho thợ lặn Regia Marina (Worn & Wound); Luminor 1949 (nhãn hiệu, **không phải bằng sáng chế** theo snippet hãng); 1993 ra thị trường dân sự với 3 phiên bản đặc biệt; Stallone đeo Luminor trong *Daylight* 1996; Vendôme mua (1997, chưa chắc năm). "Chỉ bán cho quân đội đến thập niên 1990" không đúng như viết: Wikipedia nói cung cấp cho hải quân ngưng khoảng 1970.

**Jaeger-LeCoultre Reverso (PS-45)**: bằng sáng chế Chauvot ngày 4/3/1931 (Monochrome, SJX), sĩ quan Anh chơi polo. "Hồi sinh 1991" **lệch**: hai nguồn đặt thời điểm Reverso được chú ý lại ở thập niên 1970 (đại lý Giorgio Corvo), 1991 là bản 60 năm có phức tạp. Atmos 1928 [wiki]. Richemont từ 2000 [wiki].

**Mondaine (PS-54)**: đồng hồ ga SBB Hans Hilfiker 1944; Mondaine được cấp phép từ 1986 (trang hãng). Apple dùng thiết kế không phép trong iOS 6; **khoản trả khoảng 20 triệu CHF** là tin "được đưa rộng rãi nhưng không chính thức" (Swissinfo; Tages-Anzeiger qua MacRumors). Hai bên từ chối bình luận. Quy đổi USD lệch (21 vs 21,5 triệu).

**Nomos Glashütte (PS-50)**: thành lập 1/1990 hai tháng sau sự kiện bức tường Berlin; sản xuất 1992 với 4 mẫu (Tangente, Orion, Ludwig, Tetra) [wiki]. **Năm có máy tự sản xuất DUW 1001 không xác nhận (2005 không có nguồn; 2013 có thể)**. Sản lượng ≈20.000 chiếc/năm (Wikipedia, không năm).

**Oris (PS-57)**: management buyout 1982 (Portmann, Herzog) (trang hãng); bỏ quartz: hãng nói "ngay sau đó", Wikipedia nói 1992 là lúc chỉ còn đồng hồ cơ. Aquis 2011, Calibre 110 (dự trữ 10 ngày). Độc lập: Wikipedia. Chưa có doanh thu.

**Rado (PS-49)**: DiaStar 1962, hợp kim cứng tungsten carbide + kính sapphire, "đồng hồ chống xước đầu tiên" là marketing của Rado (nguồn: Wikipedia). Schlup lập 1917, tên Rado từ 1957 (HLS). **Gia nhập Asuag (nay Swatch Group) năm 1968 (HLS), không phải 1983.**

**Movado (PS-51)**: Museum Watch Horwitt 1947 (trang hãng, Wikipedia). MoMA: 1960 (hãng, Wikipedia), một nguồn Wikipedia trích bài ghi 1958; trang MoMA 404. Doanh thu FY2026: 671,3 triệu USD (hồ sơ SEC 8-K).

**Tissot (PS-53)**: T-Touch 1999 (Wikipedia, Swatch Group "đầu tiên" là lời hãng). PRX 1978, bản 2021 "nhu cầu rất cao" (blog đại lý), không có số liệu. SSIH 1930 (Historisches Lexikon der Schweiz).

**Chopard (PS-56)**: Happy Diamonds 1976 [wiki]; xưởng Fleurier 1996; gia đình Scheufele sở hữu từ 1963. L.U.C có từ trước 1913 (quảng cáo), nên "L.U.C 1996" sai về tên. Alpine Eagle 2019, St. Moritz 1980 chỉ snippet.

**Longines (PS-48)**: Lindbergh Hour Angle 1931 (trang hãng); Weems 1927 hay 1929 lệch; Conquest đăng ký 3/4/1954 (trang hãng). **"Bấm giờ Thế vận hội 1912 Stockholm" không có nguồn đã mở nào xác nhận.** Không số liệu bán.

**Rolex (PS-31)**: Oyster 1926 chưa kiểm (rolex.com 403; Sotheby's chỉ snippet). Perpetual 1931, Datejust 1945, Submariner 1953 [wiki]; GMT-Master lệch 1954/1955 ngay trong Wikipedia; Daytona 1963 không tìm thấy. **≈1,24 triệu chiếc 2023, 1,176 triệu 2024 (LuxeConsult/Morgan Stanley qua Wikipedia, chưa mở).** Gleitze bơi eo biển 7/10/1927 [wiki].

**Apple Watch (PS-52)**: công bố 9/9/2014, giao hàng từ 24/4/2015 (Apple Newsroom). Strategy Analytics: ≈30,7 triệu chiếc 2019 vs ngành đồng hồ Thuỵ Sĩ ≈21,1 triệu (MacRumors trích; **ước tính**, Apple không công bố). 21,1 triệu của Strategy khác số xuất khẩu FH, chưa kiểm FH. ITC: kết luận 26/10/2023 (không phải 12/2023), Tòa phúc thẩm Liên bang 19/3/2026 giữ nguyên (CAFC 24-1285). Kênh: đồng hồ thông minh có nằm trong phạm vi "chỉ đồng hồ" (R1.3) không là quyết định của chủ kênh.

## Lần thử lại các trang hãng bị chặn (2026-12-18)
Tìm kiếm tìm ra địa chỉ chính xác của các trang hãng (Rolex `about-rolex/history/1926-1945` và `behind-the-crown/mastering-waterproofness`; Tudor `inside-tudor/history/...`; Vacheron `maison/timeline.html`; IWC `journal/rightful-place-genta-ingenieur-1832`). Mở thử: **HTTP 403 ở cả 11 trang HTML** (Rolex, Tudor, Vacheron, IWC, TAG Heuer). Công cụ đọc web từ chối truy cập archive.org, nên không dùng được bản lưu. Chỉ **PDF của Tudor** tải và đọc được (xem trên). Phần tóm tắt từ công cụ tìm kiếm (ví dụ "IWC nói 598 chiếc, nhưng một trang IWC khác nói hơn 1000 chiếc") **không tính là đã mở trang**, nhưng là manh mối đáng kiểm: hai trang chính của IWC có thể tự mâu thuẫn về số lượng Ingenieur SL.

## Đọc trang hãng bằng Claude in Chrome (2026-12-19)
Đã bật Claude in Chrome. Một agent Haiku mở 9 trang trong tab mới của Chrome thật và lưu chữ nguyên văn vào thư mục `sources/` (mỗi file có URL, ngày lấy, trạng thái). Mình tự đối chiếu lại các file. Đều là nguồn hãng nên nhãn tối đa là `theo hãng`.

| Trang | Trạng thái | Đọc được gì |
|---|---|---|
| Vacheron `historiques-222` | OK | "Launched in 1977, the original 222…"; "released for its 222nd anniversary" → **222 năm 1977: theo hãng** |
| Vacheron `timeline` | OK | 1755: hợp đồng học việc đầu tiên của Jean-Marc Vacheron; hãng tự nhận "oldest watch manufacturer with an uninterrupted watchmaking history" → **lời hãng**, vẫn là điểm tranh cãi. Timeline ghi 1996 là Saltarello; **không thấy Overseas** |
| IWC `specials/gerald-genta` | OK | "Ingenieur SL, Ref 1832, was launched in 1976"; "Only a little more than 1000 pieces were produced during the following years." Con số 598 **không có** ở trang này |
| IWC `journal/rightful-place…1832` | PARTIAL | Chỉ lấy được một khối quảng cáo, không phải bài. **Chưa kiểm 598 chiếc** (con số này chỉ có trong tóm tắt tìm kiếm) |
| Tudor `tudor-and-marine-nationale` | OK | Quan hệ với Hải quân Pháp "dates back to the beginning of 1956" (G.E.R.S. Toulon nhận Oyster Prince Submariner để thử); ref. 7924 năm 1958; 7928 năm 1959; 7016 năm 1969; **1974: 7016 là mẫu đầu có khắc "TUDOR M.N."** |
| Tudor `submariners-1954-1968` | OK | Oyster Prince Submariner ref. 7922 ra năm 1954. Không nhắc Hải quân Mỹ |
| Rolex `mastering-waterproofness` | OK | Trang về kiểm tra chống nước (thêm 25% độ sâu), **không có Oyster 1926 hay Gleitze** |
| Rolex `history/1926-1945` | PARTIAL | Chỉ lấy được một đoạn (Malcolm Campbell 1935). **Chưa kiểm Oyster 1926** |
| TAG Heuer `history-1985-2004` | BLOCKED | Chỉ có thông báo chống bot. Không lách. **Chưa kiểm 1985/LVMH** |

Hệ quả: Tudor, Vacheron (222) nâng lên `theo hãng`. Rolex Oyster 1926, IWC 598 chiếc, TAG 1985 vẫn **chưa kiểm**.

## Vòng bằng chứng 2 (2026-12-19): ghi đè các dòng cũ khi có lệch

File gốc nằm ở `sources/`. Chỉ mốc có trang đã mở mới tính; snippet không tính.

**Audemars Piguet Royal Oak (PS-34)**
- Giá 1972: **3.650 CHF** ở hai nơi: bài Sotheby's 22/4/2022 ("initially priced at 3,650 Swiss Francs… more expensive than a gold Patek Philippe dress watch and over ten times the cost of a Rolex Submariner") và lời Martin Wehrli trên AP Chronicles ("at a price of 3,650 Swiss francs"). Cùng trang AP ghi thêm "In 1972, the Royal Oak sold CHF 3,300" mà chưa giải thích. 3.740 (WatchProSite) và Antiquorum (404) chưa kiểm.
- Bán: AP "sales reached 490 units as early as 1972"; bảng sản xuất 5402: 491 (1972), 543 (1973); Sotheby's "inaugural run of 1,000 pieces took three years". Sản xuất ≠ bán nên chưa mâu thuẫn rõ.
- Genta: phác thảo "overnight", đêm 10–11/4/1970; nguồn gốc là cuộc phỏng vấn ghi âm Genta trả lời AP, AP tự ghi "recollections can become somewhat hazy". Nhãn: theo hãng.
- Cảnh báo quy trình: hai agent từng mở hai trang Sotheby's khác nhau (một bài, một trang lô) và báo cáo mâu thuẫn; phải ghi đúng URL khi trích.

**Apple Watch (PS-52)**
- Phán quyết Tòa phúc thẩm Liên bang 24-1285: "Decided: March 19, 2026"; "On October 26, 2023, the Commission issued its final determination"; "limited exclusion order… barring importation"; kết "AFFIRMED". **Chắc chắn** (văn bản đã đọc).
- Apple 10-K FY2025: Wearables, Home and Accessories 35.686 triệu USD (2025), 37.005 (2024), 39.845 (2023); Watch nằm trong nhóm này, không tách riêng. **Chắc chắn** về việc Apple không công bố riêng số Watch.
- Strategy Analytics 30,7 triệu vs 21,1 triệu: chỉ có bản MacRumors; Business Wire 403; phương pháp chưa biết. FH 2019: chưa có số đơn vị (trang 404).

**Swatch (PS-42)**
- Swissinfo 2003: ra mắt ở Zurich 1/3/1983, 12 mẫu giá 39–50 CHF; "one million were sold within 12 months"; ≈3,5 triệu đến cuối 1984. **Sửa lại dòng cũ:** "mục tiêu 1 triệu" lấy từ Wikipedia không được Swissinfo xác nhận; Swissinfo nói đã bán 1 triệu trong 12 tháng. Nguồn khác (snippet): 1,1 triệu, hoặc 400.000 nửa năm đầu.
- Báo cáo nửa năm 2022: câu "The phenomenal success of the MoonSwatch for the Swatch brand as well as Omega underscores the strength of the Group's…" (câu bị cắt). Không thấy "+50%" của Hayek trong trang đã đọc.

**Seiko (PS-28)** (nguồn: Bảo tàng Seiko, trang Seiko, báo cáo IR 2025 — tất cả là nguồn hãng)
- Astron: 25/12/1969, 450.000 yên (vỏ vàng 18K), "±0.2 seconds daily (monthly within ±5 seconds)" → dùng **±5 giây/tháng**, đừng nói "mỗi ngày". Bảo tàng Seiko: IEEE Milestone 2004 (Seiko Epson, nhóm Nakamura), JSME di sản cơ khí 7/8/2014; trang IEEE/JSME/Smithsonian chưa mở được.
- Olympic 1964: Seiko "formally appointed as the official timer". Cùng bảo tàng viết phát triển đồng hồ bấm giờ quartz "had been underway since the Tokyo Olympic Games", nên "quartz ở Tokyo 1964" chưa chắc.
- GS: 44GS "first Grand Seiko model manufactured by Daini Seikosha"; 45GS 36.000 vph. Năm 1967/1968 của hai mẫu này chưa nằm trong câu trích đã mở. **45KS (1968–1974, "last of the 36,000 A/h movements from Daini") và 56KS xuất hiện ở một trang sưu tầm; 44KS không tìm thấy.**
- 2017: thông cáo 23/3/2017 "presenting Grand Seiko as an entirely separate brand". Credor 1974 và tách 2019: chỉ trang di sản Seiko Mỹ; niên biểu tập đoàn không ghi Credor.
- King Seiko: 1961; thông cáo 25/1/2022: 5 mẫu, cảm hứng KSK 1965, Cal. 6R31 dự trữ 70 giờ.
- Báo cáo IR Seiko 2025: chiến lược Global Brands từ 2017; "Grand Seiko has experienced a dramatic sales increase in overseas markets, especially the United States, during the past decade." Chưa có số tuyệt đối cho Grand Seiko, Astron hay Seiko 5 trong phần đã đọc.

**Rolex và IWC (vòng 2, Chrome, đã đối chiếu file)**
- **Rolex Oyster 1926: theo hãng, đã xác nhận.** Trang Oyster Story: "In 1926, the invention of the Oyster marked a major breakthrough in watchmaking"; chú thích mốc "1926 – The first waterproof wristwatch by Rolex: the Oyster." Trang lịch sử 1926–1945: "In 1926, the creation by Rolex of the first waterproof and dustproof wristwatch…" (bị cắt). Đây là lời hãng ("first" là danh hiệu của Rolex; trang tự nhắc 1922 Submarine ở bản tìm kiếm, chưa mở).
- **Gleitze 1927:** chỉ có chú thích bị cắt "A front-page advert heralds the cross-channel feat of celebrated swimmer Mercedes Gleitze". Thân bài 1927 bị cắt ở "In 1927 a Rolex Oys". Rolex nạp trang động nên công cụ chỉ thấy khoảng 100 ký tự mỗi thân bài; cần cách chụp khác (script trong trang hoặc lưu tay).
- **IWC Ingenieur SL: các trang IWC tự mâu thuẫn.** Trang 50 năm: "only 598 pieces were manufactured between 1976 and 1982". Thông cáo báo chí: "between 1976 and 1983 only 598 pieces were made". Trang specials/gerald-genta: "Only a little more than 1000 pieces were produced during the following years." Bài journal: nạp lười, **không thấy 598**. Hai bản kỷ niệm 2026 giới hạn 1.150 chiếc mỗi bản. → Kể là "theo hãng, con số lệch: 598 (1976–1982/83) hoặc hơn 1.000".

## Chưa mở được (báo cáo trung thực)
rolex.com, tudorwatch.com, vacheron-constantin.com, iwc.com (một phần), watchtime.com, hypebeast.com, bloomberg.com, Business Wire, Smithsonian, FHS (Liên đoàn đồng hồ Thuỵ Sĩ), MoMA, Hodinkee (không thử). Mọi mốc dựa vào các trang này là `chưa kiểm chứng`.
