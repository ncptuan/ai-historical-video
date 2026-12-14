---
topic: watch brand origin business stories
type: domain
decision: Assemble about 30 sourceable watch-brand origin dramas for a future content slate. Do not pick episode one.
preset: custom
validation: normal
subagents: '6'
max_sources_per_round: '10'
max_depth: '2'
created: 2026-12-14T15:04
---

- (decision) Approved plan 2026-12-14: domain research, explore shape, breadth-first. Six clusters (quartz crisis; near-death revivals; founder bets and betrayals; Japan-US-Germany-Russia; group deals and small brands; myths and documented disputes). Target ~30 story candidates, each with brand, period, abyss, reversal, candidate lesson, debate angle, and URLs actually opened. Not a full per-episode research file. Knobs: 6 parallel assistants, 10 sources per round, depth 2, validation normal. Output under _bmad-output because _bmad config scripts are not installed; skill defaults used.
- (event) Round 1 started 2026-12-14: six breadth-first assistants (quartz, revival, founders, nonswiss, groups, disputes), 10 sources and 15 tool calls each. Digests expected in digests/*-r1-1.md.
- (source) Quartz round 2 batch, accessed 2026-12-14: Swatch Group history; Omega chronicle 1983; Donze MPRA 2011-04; Swiss Federal Council message 1983-10-11; Presence Switzerland 2025-11; Commoncog Rolex case; Watchfinder 2021-11; Hodinkee Thompson 2017-10; Donze EBHS 2019-06.
- (claim) ref=[4] status=verified class=historical-event pub=1983-10 — On 29 June 1983 ASUAG shareholders tied a restructuring to a merger with SSIH; banks waived claims up to CHF 30 million and supplied a further CHF 392.5 million by setting off claims.
- (claim) ref=[5] status=verified class=historical-event pub=2025-11 — Banks hired Hayek; the 1983 merger of ASUAG and SSIH created SMH. Direction agrees with the federal message and Donze 2011.
- (claim) ref=[3] status=disputed class=historical-event pub=2011-04 — Bank money: Donze says more than CHF 900 million into both groups in 1981-1983; Hodinkee 2017-10 says more than SF 550 million; the federal message itemizes a different ASUAG-only 1983 recapitalization. Do not average.
- (claim) ref=[2] status=disputed class=brand-account pub=unknown — Hayek CEO year: Omega chronicle says 1983; Swatch Group history says 1985; Donze 2011 says managed since 1986.
- (claim) ref=[3] status=unverified class=historical-event pub=2011-04 — SSIH unit sales fell from 12.4 million watches in 1974 to 1.9 million in 1982, staff from 7300 to 3400. Single scholar this run.
- (claim) ref=[7] status=disputed class=historical-event pub=2021-11 — Rolex ref 5100: Watchfinder says shared Beta 21 and own calibre in 1977; Hodinkee 2017-10 caption says in-house quartz in 1970.
- (claim) ref=[6] status=unverified class=historical-event pub=unknown — Rolex COSC certifications 230341 in 1974 and 135501 in 1976, via Commoncog retelling Donze. Book and COSC not opened.
- (claim) ref=[9] status=unverified class=historical-event pub=2019-06 — Longines technical committee suppressed in 1984 and R&D plus production ended in 1988. Corroborating 2011 paper is the same author.
- (event) Quartz cluster closed on coverage after round 2. Round 1 fetch failed (0 stories). Five candidates written to digests/quartz-r2-1.md and the report section. Open contradictions: CEO year, bank totals, Rolex ref 5100 calibre.
- (source) Nonswiss round 2 batch, accessed 2026-12-14: Seiko Museum; Seiko Group history; Seiko 100 Stories; Casio G-Shock origin PDF; Nippon.com 2021-11; Lange heritage page; Watchpro Q&A supplied by Lange 2014-07; Armbanduhren Blumlein interview 1999; LancasterOnline 2015-07 and 2023-07; Kansas Historical Society 2012-05; Encyclopedia.com Timex article.
- (claim) ref=[10] status=unverified class=brand-account pub=unknown — Seiko says the 1923 fires destroyed the factory and about 1500 customer repairs were replaced free, with selling resumed by November and the Seiko name on a watch in 1924. Three Seiko pages agree. No outside publisher opened.
- (claim) ref=[12] status=disputed class=brand-account pub=unknown — Surviving Seiko prototypes: the museum says one finished the day before the quake; 100 Stories says six prototypes and two survivors.
- (claim) ref=[13] status=disputed class=brand-account pub=unknown — G-Shock team size: Casio booklet says three people; Nippon.com 2021-11 says eight. Both say more than 200 prototypes and a 1983 launch.
- (claim) ref=[14] status=unverified class=historical-event pub=2021-11 — Nippon.com says Casio has sold more than 130 million G-Shocks. Single magazine this run.
- (claim) ref=[17] status=verified class=historical-event pub=1999 — Lange Uhren GmbH was founded on 7 December 1990 and Blumlein's VDO watch group took a majority by capital increase. Lange's own Q&A gives the same founding date.
- (claim) ref=[19] status=unverified class=historical-event pub=2023-07 — Hamilton closed the Lancaster plant in 1969, about 750 employees, and moved production to Switzerland. Both articles are LancasterOnline. Smithsonian page timed out.
- (claim) ref=[21] status=unverified class=historical-event pub=unknown — Timex sales passed five million by 1958 and were one in three US wristwatches by the end of the decade. Encyclopedia.com cites a 1998 book published by Timex.
- (event) Nonswiss cluster closed on coverage after round 2. Round 1 opened no on-topic page. Five candidates in digests/nonswiss-r2-1.md. Not opened: Russian brands, Bulova Accutron.
- (source) Revival round 2 batch, accessed 2026-12-14: Hodinkee Biver 2014-07; Donze MPRA already opened; Hodinkee Vermot 2016-10; Grail Watch RTS transcript 2023-07; Time2tell Universal; Ulysse Nardin heritage; Worldtempus press release 2010-09; IWC Time Shapers PDF 2018; Uhren 1997 via TimeZone.
- (claim) ref=[22] status=disputed class=historical-event pub=2014-07 — Blancpain purchase price: Hodinkee says 22000 CHF with an unnamed friend; Donze 2011-04 says CHF 18000 in 1983 with Jacques Piguet. Both say the bet was mechanical complications rather than quartz.
- (claim) ref=[22] status=unverified class=historical-event pub=2014-07 — Hodinkee alone says the Blancpain name had been dormant since 1961.
- (claim) ref=[3] status=unverified class=historical-event pub=2011-04 — Blancpain gross sales rose from CHF 8.9 million in 1985 to CHF 56 million in 1991. Donze cites newspapers not opened this run.
- (claim) ref=[24] status=verified class=historical-event pub=2016-10 — Charles Vermot preserved El Primero tooling after the quartz-era order to scrap it, and that tooling was used to restart production. Hodinkee and a transcript of his RTS interview agree on the act.
- (claim) ref=[24] status=unverified class=historical-event pub=2016-10 — Hodinkee alone says the Rolex El Primero contract was about 7 million Swiss francs over ten years.
- (claim) ref=[26] status=unverified class=historical-event pub=unknown — Time2tell says Universal Geneve stopped movement production in 1982, sold the machines in 1983, and was no longer a manufacture. Single site; its 1982 bulletin footnote was not opened.
- (claim) ref=[28] status=unverified class=brand-account pub=2010-09 — Schnyder bought Ulysse Nardin in 1983 and called it a shell. The heritage page and the press release are both the brand's account.
- (claim) ref=[30] status=verified class=historical-event pub=1997 — VDO took over a hurting IWC in 1978 and Blumlein described the repair as bare bones. IWC's own press history agrees on the 1978 takeover and the mechanical turn.
- (event) Revival cluster closed on coverage after round 2. Five candidates in digests/revival-r2-1.md. Price fight on Blancpain: 18000 vs 22000 CHF. Jaeger-LeCoultre left as a lead.
- (source) Disputes round 2 batch, accessed 2026-12-14: Omega Baselworld 2009 press book; Omega chronicle 1965; Fratello 2026-07; Fifth Circuit 22-10866 opinion 2024-01-26. NTRS 19730023108 opened and discarded: Apollo 17 heat flow, no watches. Round 1 pages already opened: Livemint 2012-10, Smithsonian Magazine 2014-06, Hodinkee Fifty Fathoms 2013-08, Phillips 2017-10, Hodinkee Newman dial 2014-04.
- (claim) ref=[31] status=disputed class=historical-event pub=2012-10 — An 1810 Breguet order for Caroline Murat is called the first wristwatch. Smithsonian Magazine 2014-06 says formal women's wristwatches already existed in the 18th and 19th centuries.
- (claim) ref=[33] status=unverified class=disputed pub=2013-08 — Hodinkee alone, among pages opened, calls the 1953 Fifty Fathoms the first modern dive watch and places the Submariner a year later. Rolex and Blancpain pages were not opened.
- (claim) ref=[34] status=verified class=historical-event pub=2017-10 — Phillips reports Paul Newman's Daytona sold for 17,752,500 dollars in October 2017. The nickname's magazine-cover origin is a separate claim and Hodinkee 2014-04 calls that origin unsubstantiated.
- (claim) ref=[36] status=disputed class=brand-account pub=2009 — Omega's 2009 book says only the Speedmaster passed NASA tests finished 1 March 1965 and does not name the other two brands. Fratello 2026-07 names them Rolex 6238 and Longines-Wittnauer 235T from Omega archives the magazine says it saw. The NASA memo was not opened.
- (claim) ref=[39] status=verified class=historical-event pub=2024-01 — The Fifth Circuit affirmed that BeckerTime's modified watches sold as Genuine Rolex infringed Rolex trademarks, and that laches barred disgorgement of profits.
- (event) Disputes cluster closed on coverage after round 2. Five candidates. NASA's own test memo was not opened; the NTRS file fetched was the wrong paper. Cartier Santos still unopened.
- (source) Founders and groups batches filed from digests opened 2026-12-14: Revolution Rolex timeline 2025-03; Hodinkee Cartier Tank 2025-04; Revolution Schneider 2025-12; Richemont history; three Revolution Hublot pages; Revolution Journe 2023-05; Monochrome Moser 2020-07; Revolution Moser 2024-09; swissinfo 2013-10, 2016-10, 2020-07; Revolution COMCO 2019-12.
- (claim) ref=[40] status=unverified class=historical-event pub=2025-03 — Wilsdorf founded the Hans Wilsdorf Foundation in 1945, and Charles and Jean Stern bought Patek Philippe in 1932. Both sentences are one Revolution article. No Patek or foundation page opened.
- (claim) ref=[41] status=unverified class=historical-event pub=2025-04 — After Pierre Cartier's death in 1964, Cartier Paris was sold to Harry and Edward Danziger. One Hodinkee page.
- (claim) ref=[42] status=unverified class=historical-event pub=2025-12 — Breitling came up for sale in 1979. The page does not say bankruptcy.
- (claim) ref=[43] status=unverified class=brand-account pub=unknown — Richemont's own timeline says the 1988 spin-off, the Vendome listing, and later acquisitions of Lange, IWC, and Jaeger-LeCoultre. No second publisher.
- (claim) ref=[44] status=unverified class=historical-event pub=2026-10 — Biver joined Hublot in 2004, launched the Big Bang in 2005, and LVMH bought the brand in 2008. Three Revolution pages. One of them spells the buyer LMVH and adds a fivefold sales rise.
- (claim) ref=[47] status=unverified class=historical-event pub=2023-05 — Journe raised the atelier by selling 20 tourbillons at 27500 Swiss francs with payment in advance. One auction essay.
- (claim) ref=[50] status=verified class=historical-event pub=2013-10 — COMCO blocked an immediate ETA supply cut in 2013 and set a phase-down through 31 December 2019. Swissinfo 2016-10 confirms COMCO then refused to loosen that timetable.
- (claim) ref=[48] status=unverified class=historical-event pub=2020-07 — Moser presented a cheese-case watch in 2017 and dropped the Swiss Made label. The Federal Council text was not opened.
- (event) Run closed 2026-12-14. Six clusters written. 29 candidates. Duplicate revival and disputes notices were already incorporated before the founders and groups digests were filed. Episode one was not chosen.
