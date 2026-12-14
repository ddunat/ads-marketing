# ads-marketing

Google Ads management for DC Building Inspectors (account 538-044-4374, campaign
"Building Inspection Leads - DAVID DUNAT", id 22176911422). Moved here from the
`claude/google-ads-review-uwxh6c` branch of `ddunat/DC-Inspect-App`.

| File | What it is |
|---|---|
| `ads-keyword-routine-prompt.md` | The daily 07:49 Melbourne keyword review: performance, search-term negatives, verification traps, keyword rules. The source of truth for the routine's prompt. |
| `ads-dashboard.html` | Scale-or-hold dashboard (LTGP : CAC ≥ 3:1 gate), published as a claude.ai Artifact with live Windsor.ai data. Omits the `<!doctype>` skeleton, which the Artifact platform supplies. |

## Change log
- **7 Oct 2026** — Saturday removed from the ad schedule (Mon–Fri only, Friday −20%).
- **9 Oct 2026** — negatives added (PHRASE): `first national`, `property evaluators`, `water leak detection`. All three verified live.
- **13 Oct 2026** — negatives added (BROAD): `buywiseinspections` (competitor domain, $30.58 click) and `buywise`. A PHRASE `buywise` already existed but cannot block the one-word domain search — negatives match whole words. Both verified live.
- **20 Oct 2026** — negative added (BROAD): `bhk` (Indian real-estate term for bedroom/hall/kitchen; "3 bhk house" was property browsing, not an inspection search). Verified live; brand term `dcinspect` confirmed not negated.
- **22 Oct 2026** — negative added (PHRASE): `australian property & building inspections` (competitor brand, $1.25 click). Verified live, but redundant: PHRASE `australian property & building` and `australian property and building` already existed — Google likely ignores the "&", so the older negatives may not be catching this variant. Brand control `dc building` confirmed not negated.
- **24 Oct 2026** — negative added (BROAD): `termguard` (termite-barrier product brand, $26.98 click — not an inspection search). Verified live and genuinely new; brand control `dc building` confirmed not negated.
- **26 Oct 2026** — target CPA raised **$70 → $80** (one-week test David approved 21 Oct). Condition met: Wed 21 $99.58, Thu 22 $124.17, Fri 23 $104.63, each under $150. Verified live (`campaign_maximize_conversions_target_cpa_micros` = 80000000). Baseline to beat, 19–23 Oct at $70: $763.45, 85 clicks, 12 conversions, $63.62 each. Review after Fri 30 Oct.
- **29 Oct 2026** — negative added (PHRASE): `sha com au` (searcher typing a competitor's web address, "http sha com au inspections", $7.19 click). Verified live and genuinely new; brand control `dc building` confirmed not negated.
- **7 Nov 2026** — 4 negatives added (PHRASE): `gary whitford`, `paul byres`, `supreme inspections` (named competitor inspectors) and `simonds maintenance` (builder maintenance line, "simonds maintenance contact", $31.37 click). All 4 genuinely new (1,300 → 1,304 negatives) and verified live; brand control `dc building` confirmed not negated. Catch-up run after Windsor was disconnected 5–7 Nov.
- **17 Nov 2026** — 2 negatives added (PHRASE): `wall repairing` (wrong service, $44.76 for one click on 16 Nov) and `master building inspectors` (competitor brand, from "master building inspectors reviews"). Both verified live on a fresh read-back; `resiwise` control still present. Left alone: "building inspections melbourne reviews" (could be a customer comparing inspectors).
- **22 Nov 2026** — 1 negative added (EXACT): `homes` (the bare one-word search, $7.80 for one click; property browsing, not an inspection search). EXACT so it blocks only that search and not things like "new homes handover inspection". Verified live on a fresh read-back, 1 genuinely new; `resiwise` control still present.
- **15 Dec 2026** — 1 negative added (PHRASE): `love and co` (real-estate agency, from "love and co epping", $14.10 for 2 clicks). Suburb `epping` left alone. Verified live on a fresh read-back (1,330 campaign negatives; `love and co` present once as PHRASE); `resiwise` control still present, brand terms `dc building` / `dc inspections` confirmed not negated. `ronak gami` still absent from the read-back.
- **14 Nov 2026** — 1 negative added (BROAD): `resiwise` (competitor, from search term "resiwise building"). Verified live; `conti group` control still present. `ronak gami` is again missing from the read-back (absent in 3 of 5 reads since 11 Nov, even after being re-pushed on 13 Nov). Not re-pushed again. Needs checking in the Google Ads UI: either the Windsor read is dropping it or something is removing it.
- **13 Nov 2026** — 1 negative added (PHRASE): `conti group` (competitor, from search term "conti group building consultants"). Verified live (1,310 → 1,311). `ronak gami` was missing from two read-backs, so it was re-pushed and then confirmed present; a later read dropped a different long-standing negative (`true view home inspections`), so Windsor's criteria read-back seems to drop a row now and then. Treat one missing row as unconfirmed, not removed. Brand terms not negated.
- **11 Nov 2026** — 2 negatives added (PHRASE): `ronak gami` and `david raw` (named competitor inspectors; `david raw building inspector` was already negated, `david raw` widens it). Verified live; brand controls `david dunat` and `dc building` confirmed not negated.
