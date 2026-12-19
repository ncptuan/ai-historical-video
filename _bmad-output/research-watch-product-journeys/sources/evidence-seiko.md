# Evidence: Seiko product journey

Method: every finding below comes from a page actually opened with WebFetch. Search snippets were not used as evidence. Quotes are verbatim from the fetched page, limited to 30 words or fewer. Pages that returned 403, timed out, or could not be parsed are listed as BLOCKED or UNREACHABLE.

## Blocked or unreachable sources

- https://www.si.edu/object/nmah_1204788 (Smithsonian): BLOCKED, HTTP 403.
- https://ethw.org/Milestones:Electronic_Quartz_Wristwatch%2C_1969 (IEEE Milestone): BLOCKED, HTTP 403.
- https://theseikoguy.com/?p=209 (Astron unit count): BLOCKED, HTTP 403.
- https://olympics.com/ioc/news/technological-innovations-at-the-olympic-games-tokyo-1964 (IOC): UNREACHABLE, timed out on 3 attempts.
- https://jsme.or.jp/kikaiisan/heritage_066_en.html (JSME official entry): UNREACHABLE, timed out on 2 attempts.
- https://www.seiko.co.jp/en/ir/library/pdf/SEIKO_value_report_2025_all.pdf and SEIKO_value_report_2025_04.pdf (Seiko IR): fetched, but the PDF returned as raw binary with no readable text. Saved locally at /Users/tuanngo/.claude/projects/-Users-tuanngo-Documents-Work-github-ai-historical-video/008ad77a-56a1-49f7-905d-e512d9152e1c/tool-results/webfetch-1797642487699-e0k0uh.pdf. Text extraction still needed.

## Question 1: Quartz Astron launch (25 Dec 1969), price (450,000 yen), accuracy claim

Status: CONFIRMED for date and price. Accuracy is CONFIRMED with a nuance: Seiko gives both a per-day and a per-month figure.

- Date and price. URL opened: https://museum.seiko.co.jp/en/seiko_history/milestone/milestone_03/ (Seiko Museum, company museum; brand-owned primary record).
  - Quote (date): "December 25, 1969"
  - Quote (price): "450,000 Yen (18K gold-cased)"
- Accuracy. Same URL.
  - Quote: "a daily difference of ±0.2 seconds (monthly difference within ±5 seconds)"
  - Reading: the manufacturer's claim is ±5 seconds per MONTH, with a daily figure of ±0.2 seconds given alongside. Do not state "per day" as the headline accuracy claim.
- IEEE awards, same URL.
  - Quote: "2002 Corporate Innovation Recognition Award: Seiko Epson Corporation" and "2004 Milestone Award: Seiko Epson Corporation Nakamura Team"
- JSME designation, URL opened: https://museum.seiko.co.jp/en/seiko_history/milestone/milestone_02/ (Seiko Museum).
  - Quote: "On August 7, 2014 (Day of Mechanical Engineering), the Japan Society of Mechanical Engineers"
  - Quote: "the world's first quartz wristwatch, the Quartz Astron (1969)."
  - Note: the JSME's own entry (heritage_066) could not be opened, so this rests on Seiko's account of the designation.
- IEEE Milestone date (25 Nov 2004): NOT verified on a fetched page. ETHW was blocked. The 2004 year is supported only by Seiko's own museum page above.

## Question 2: 1964 Tokyo Olympics timing role

Status: CONFIRMED for the role (official timer). Equipment is CONFLICT or NOT FOUND.

- URL opened: https://www.seiko.co.jp/en/sports/history/ (Seiko corporate sports history; brand source).
  - Quote: "First time acting as official timer for the Olympics" (section heading)
  - Quote: "Seiko was formally appointed as the official timer."
- URL opened: https://museum.seiko.co.jp/en/seiko_history/milestone/milestone_07/ (Seiko Museum).
  - Quote: "Seiko has served as the official timer for sports competitions of many kinds both at home and overseas" (page continues "since the 18th Olympic Games in 1964 in Tokyo").
  - Quote: "The development of quartz stopwatches had been underway since the Tokyo Olympic Games."
  - Quote on Tokyo instruments: "most instruments used at Tokyo 'functioned poorly under cold winter conditions.'" The same page gives 583 timing devices across 26 models, but for the 1972 Sapporo Games, not Tokyo.
- CONFLICT: Seiko's museum says quartz stopwatch development was underway "since the Tokyo Olympic Games", which implies quartz timing had not yet been developed for Tokyo. Seiko's other materials (search snippets only, not opened) claim a quartz master clock was used at Tokyo 1964. Not resolved.
- Olympic records (IOC, official report): NOT FOUND, because olympics.com timed out on every attempt.

## Question 3: Grand Seiko 1960 (Caliber 3180), King Seiko 1961, Daini vs Suwa, model names

Status: Mixed. 44GS and 45GS are CONFIRMED as Grand Seiko names. 45KS is CONFIRMED only in a collector site. 44KS is NOT FOUND. 56KS is CONFIRMED only in a collector site. The rivalry explanation is NOT FOUND in an opened source.

- Grand Seiko history. URL opened: https://www.grand-seiko.com/au-en/about/history (brand history; brand source).
  - Quote: "Grand Seiko was born with the determination to create watches of high precision and quality"
  - Quote: "The Caliber 3180 featured numerous mechanisms to achieve high accuracy"
  - The page does not say the 3180 was made at Suwa. That attribution is not confirmed in an opened source.
  - Quote on 1967: "In 1967, Daini Seikosha placed 2nd and Suwa Seikosha placed 3rd for the Series Prize"
  - Quote on 1968: "In 1968, in its first appearance at the Geneva Observatory Competition, Suwa Seikosha took 4th through 10th place"
  - Quote on the 44GS: "The 44GS was the first Grand Seiko model manufactured by Daini Seikosha."
  - Quote on the 45GS: "the manual-winding 36,000 vibrations per hour (5 Hz) 45GS was introduced"
  - The page does not call the Daini/Suwa relationship a "rivalry." Rivalry framing is NOT FOUND in an opened source.
- 44GS 1967 year: NOT confirmed on a fetched page. The 1967 date is from search snippets only.
- 45GS 1968 year: NOT confirmed on a fetched page. Caution: Seiko Museum page https://museum.seiko.co.jp/en/collections/grand_seiko/collect012/ (fetched via http redirect) covers the "45GS V.F.A." with Time/Period "1969". That is a different model, not the 1968 45GS.
- King Seiko 1961. URL opened: https://www.seikowatches.com/us-en/special/heritage (brand heritage page).
  - Quote: "King Seiko debuted in 1961, offering a compelling blend of performance and refined design."
- 45KS. URL opened: https://kingseiko.afka.net/45KS.html (hobbyist collector site, not a museum or major publication).
  - Quote: "King Seiko 45KS was a luxury watch produced by Daini Seikosha for Seiko from 1968 to 1974."
  - Quote: "It was also the last of the 36,000 A/h movements from Daini."
- 56KS. Same URL (collector site).
  - Quote: "the last hand-built King Seiko, with the King Seiko 56KS and King Seiko 52KS" using automated movements. The page does not describe the 56KS in detail.
- 44KS. Same URL. The page mentions 44KS only in a navigation menu and gives no description. Status: NOT FOUND as a real reference.
- Reputable publications (Seiko Museum, major watch press) listing 44KS, 45KS, or 56KS: NOT FOUND in opened pages.

## Question 4: Credor 1974 launch and Grand Seiko / Credor separation (2017 / 2019)

Status: CONFIRMED for Grand Seiko 2017 (press release). Credor 1974 and 2019 are supported only by a brand page, and no Seiko press release for 2019 was found. CONFLICT with the Seiko group chronology.

- Grand Seiko 2017 press release. URL opened: https://www.seikowatches.com/nz-en/news/20170323-5497741265 (Seiko brand press release, dated 23 Mar 2017).
  - Quote: "we are today taking one step further and presenting Grand Seiko as an entirely separate brand."
- US heritage page. URL opened: https://www.seikowatches.com/us-en/special/heritage (brand page).
  - Quote: "In 1974, Credor was born"
  - Quote: "Credor became independent from the Seiko brand" (dated 2019)
  - Quote: "In 2017, Grand Seiko became an independent brand"
- CONFLICT. Seiko group chronology, URL opened: https://www.seiko.co.jp/en/group/history/chronology.html. The fetched page had no entry mentioning Credor, and its only Grand Seiko entry was for 2017: "Made Grand Seiko an independent brand". The 2019 Credor separation is therefore on the US heritage page but absent from the group chronology.
- Credor 2019 press release: NOT FOUND in an opened Seiko source.

## Question 5: King Seiko revival 2022

Status: CONFIRMED.

- URL opened: https://www.seikowatches.com/se-en/news/20220125 (Seiko regional press release, dated 25 Jan 2022).
  - Quote: "The first collection comprises five new timepieces"
  - Quote: "is inspired by the 1965 King Seiko KSK"
  - Quote: "Powered by Caliber 6R31, the watch delivers a power reserve of 70 hours"
  - Availability: the release says the watches were to be available from February 2022.
- Brand heritage page (https://www.seikowatches.com/us-en/special/heritage): "Originally born in 1961, King Seiko was revived in 2022."
- The second 2022 release (2 Jun 2022, KSK re-creation) appeared in search snippets only and was not opened. Treat as UNVERIFIED.

## Question 6: Evidence of success

Status: NOT FOUND for all three figures in opened sources.

- Astron units in the first year: NOT FOUND. The theseikoguy source was blocked. The Smithsonian record was also blocked.
- Seiko 5 cumulative units: NOT FOUND. Seiko Museum launch year for the Seiko 5 ("Seiko Sportsmatic 5", 1963) appeared only in search snippets and was not opened.
- Grand Seiko growth and sales: NOT FOUND. The IR value report PDF (2025 editions) could not be read as text. Snippet-only claims that Grand Seiko had a "dramatic sales increase" in overseas markets and that Global Brands were about 70% of completed-watch sales are UNVERIFIED.
- Group consolidated sales (snippet only, not opened): the search result reported about JPY 335.7 billion. The fiscal-year label was inconsistent in the snippet. Do not use without verification.

## Unresolved

1. IEEE Milestone official text and the 25 Nov 2004 dedication date: ETHW blocked (403). Needs the IEEE or ETHW page via another route.
2. Smithsonian Astron description (accuracy, price, production run): blocked (403).
3. Olympic primary record for 1964 timing equipment (quartz vs mechanical): olympics.com unreachable. Also conflicts with Seiko's own museum ("development ... underway since the Tokyo Olympic Games").
4. JSME heritage entry No. 66 (official text): unreachable. Only Seiko's account was read.
5. Daini vs Suwa rivalry explanation: no opened source describes it as a rivalry. Grand Seiko history gives competition results only.
6. Caliber 3180 manufacturing site (Suwa) and the 1960 year: the brand page does not confirm the factory.
7. 44GS 1967 and 45GS 1968 dates: not in a fetched quote. 45GS 1969 entry on the museum page refers to the "45GS V.F.A.", a different model.
8. 44KS: no real reference found. 45KS and 56KS: only a hobbyist site. A major publication or Seiko Museum listing is still needed.
9. Credor 2019 separation: no Seiko press release found. The group chronology does not list it.
10. Astron units produced, Seiko 5 cumulative units, Grand Seiko sales: all NOT FOUND. Needs text extraction of the Seiko IR PDF (saved at the local path above) or the securities report.
11. Second 2022 King Seiko release (2 Jun 2022): not opened.
