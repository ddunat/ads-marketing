# AU carousels round 1 (2026-10-25): 10 static carousels, Meta lead form

David asked for static carousel ads built the same way as the HR ones, using the Meta lead form. He wanted 5 pre-purchase and 5 construction, with prices shown on construction only ($3,095). Audiences: first home buyers, investors, auction buyers and private-sale buyers. **Strict target: cost per lead ≤ A$30.**

- Copy and Jeremy scores are in `copy.json` (conversation 4efb7880). Card specs are in `au-*/carousel.json`, the 40 Arcads images in `img-ai/`, and the review strips in `strips/`.
- Card images for Meta are in `sites/public/img/au-*-card{1..5}.jpg`. Meta fetched them from raw.githubusercontent.com at commit d0322dd, because Windsor file upload and Railway weren't reachable from this session. Meta keeps its own copy once the ad is created.
- Structure (Jeremy): one ad per ad set, so every angle gets spend, and construction in its own campaign. Every ad set is A$10/day, Melbourne 50 km, ages 25–65, FB + IG feeds/stories/reels, no Audience Network. Campaigns and ad sets are active; the ads are paused, so nothing spends until David approves a card on the AU desk.
- **Lead angle: auction (David, 25 Oct).** The P3 ad set is A$20/day; the others stay at A$10. If all 10 are approved, the total is A$110/day.
- Form: the existing AU form `753250670189751` ("Lead Form").
- **Gap: AU GHL has no Facebook lead-form connection.** Leads stay in Meta Leads Center until David connects it in GHL, or until a Zapier relay is built.
- **GST:** if $3,095 is ex GST, the construction ads have to show $3,404.50.

| Key | Campaign | Ad set | Ad (paused) | Jeremy |
|---|---|---|---|---|
| au-p1-first-home | 120253063944870220 (Pre-purchase) | 120253063946990220 | 120253063953830220 | 9 |
| au-p2-investors | 〃 | 120253063954900220 | 120253063967190220 | 8.5 |
| au-p3-auction | 〃 | 120253063955440220 | 120253063968830220 | 9 |
| au-p4-cooling-off | 〃 | 120253063956260220 | 120253063976040220 | 9 |
| au-p5-same-day | 〃 | 120253063957290220 | 120253063977790220 | 9 |
| au-c6-pre-plaster | 120253063946060220 (Construction) | 120253063959460220 | 120253063979570220 | 9 |
| au-c7-frame | 〃 | 120253063960410220 | 120253063992560220 | 8.5 |
| au-c8-handover | 〃 | 120253063961110220 | 120253063995780220 | 9 |
| au-c9-independent | 〃 | 120253063962110220 | 120253064000390220 | 9 |
| au-c10-package | 〃 | 120253063962540220 | 120253064004930220 | 8.5 |

## Switch to landing pages (2026-11-02)
David: every AU Instant Form lead was unusable. Jeremy: stop using the Instant Form for AU (park it, don't delete) and send the carousels to the landing pages, which have the junk filters and deliver into GHL.
- New paused website ad sets in the Pre-purchase campaign (same targeting and budgets as the old lead-form ad sets; optimise for pixel Lead):
  - P1 → /first-home: ad set 120253185693600220, ad 120253185738500220
  - P2 → /investors (new page, Jeremy 8.5): ad set 120253185705850220, ad 120253186126490220
  - P3 → /auction: ad set 120253185707690220 (A$20/day like the old P3)
  - P4 → /cooling-off: ad set 120253185709220220
  - P5 → /same-day (new page, Jeremy 8.5): ad set 120253185710630220
- Payloads: `lp-switch-create.json`. Old Instant Form ads stay paused.
- C-series waits for a construction-stage page (needs David: is $3,095 incl. or ex GST?).

## 4 Dec 2026: call-ad versions (David: "don't use landing pages, make them call ads, Mon–Fri business hours")
- Higher-intent forms found on the AU page (100943435016413): Pre-purchase `1146848588307085`, Construction stages `4351356345162854`. David chose **call-only ads** instead.
- Campaign `120253742625300220` "AU Calls · Mon–Fri 8am–6pm (desk)", Leads objective, no campaign budget. Ad sets (QUALITY_CALL, Melb 50km, 25–65, day-parted Mon–Fri 8:00–18:00 advertiser time, $1,680 lifetime each, ends 2 Jan 2027): Pre-purchase `120253742627380220` (P2), Construction `120253742628980220` (C7–C10).
- Ads (same cards; last line "📞 Call us now, Mon–Fri 8am–6pm 👇"; CALL_NOW → 0483 936 872): P2 `120253742636720220`, C7 `120253742645310220`, C8 `120253742646940220`, C9 `120253742648460220`, C10 `120253742650210220`. Jeremy 8.5 (conversation 1eda3400).
- **All paused** (David: leave paused to check first). Desk cards `au-call-*` in review. On approval: turn on the call ad + ad set + campaign, and pause the matching old lead-form ad.
- Jeremy's go-live checks: ad calls must log in GHL, someone answers 8am–6pm, missed-call text-back.

## New Higher-intent forms (2026-12-22)
David built the two forms from `build/cowork-au-instant-form.md`:
- Pre-purchase: `1146848588307085` ("AU Pre-purchase · Higher intent · Nov 2026")
- Construction: `4351356345162854` ("AU Construction stages · Higher intent · Nov 2026")

The live AU ads (P2, C7–C10) were still on the old form 753250670189751. Copies on the new forms were created paused in the same ad sets (Jeremy: duplicate rather than edit in place), on the AU desk as `*-hiform` cards. On approval, pause the matching old-form ad.

| Key | Old ad (old form, live) | New ad (new form, paused) |
|---|---|---|
| au-p2-investors | 120253063967190220 | 120254012670280220 |
| au-c7-frame | 120253063992560220 | 120254012672160220 |
| au-c8-handover | 120253063995780220 | 120254012672440220 |
| au-c9-independent | 120253064000390220 | 120254012672590220 |
| au-c10-package | 120253064004930220 | 120254012672740220 |
