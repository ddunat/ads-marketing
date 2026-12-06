# Round 7 (weekly run 22 Nov 2026)

## HR — Solution aware × Family: rising damp in the kids' room (angle-matrix HR queue item 4)
Static carousels, 5 cards 1:1, Instant Form 2898956873609451. Comfort/home framing only, no health claims. Uses the same-day written report line, never the leak guarantee (this is damp, not an active leak).
Images: Arcads nano-banana-2-1 (project a48d48ea), AI illustrations only (no faces, no readings, no person shown as our team), each image used in one ad only. Specs in `hr-k*/carousel.json`, copy in `hr-copy.json`, renders in `renders/` (gitignored).

| Version | Card 1 hook | Jeremy |
|---|---|---|
| HR K1 "Boja uz pod" | Ljušti se boja uz pod u dječjoj sobi? | 8.5 · ad 120255160723980195 |
| HR K2 "Iza kreveta" | Pomaknite krevet u dječjoj sobi | 8.5 · ad 120255160731810195 |
| HR K3 "Prije uređenja" | Uređujete sobu za dijete? Prvo provjerite zid. | 7.5 → 8.5 · ad 120255160732320195 |

**Status: built, NOT in Meta, NOT on the desk.** The Jeremy MCP answered `setup_required` ("Finish setting up in the app first") on three tries, so the ≥ 8 gate can't be met. Next run (or once Jeremy is back): send the copy in `hr-copy.json`, then duplicate the HR test ad set as "HR · Angle R7: vlaga u dječjoj sobi" (paused), create the 3 ads paused, write the desk cards. David is the native-language check.

## AU — nothing new this week (deliberate)
AU killed 2 this week (P4 $33.78/lead; P5 $62.02, 0 leads). Their replacement is the R6 story cell (S1–S3 + /looked-perfect), already built and on the AU desk, which can't go into Meta until David picks the AU lead route (new higher-intent form ID, or approve the landing-page versions). 8 AU cards already wait for review; building more AU creative on a blocked route would only add to that pile.

## Weekly run 29 Nov 2026: no new build, nothing sent to Meta
- **Jeremy:** `persona_info` now answers ("Jeremy AI"), but `send_message` with K1–K3 still returns `setup_required` ("Finish setting up in the app first"). The ≥ 8 gate still can't be met, so K1–K3 stay held. They are ready to go the moment Jeremy scores them.
- **Kills this week (ISO 2026-48):** 0 AU, 0 HR. Nothing needs replacing.
- **AU:** still blocked on the lead route (new higher-intent form ID, or approval of the landing-page versions). 8 AU cards are already waiting on the desk.
- **Decision:** I'm not adding more unscored creative on top of a blocked gate. Next run: retry Jeremy first; if he scores K1–K3 ≥ 8, create them paused in a duplicated HR test ad set and write the desk cards.

## 4 Dec 2026: K1–K3 built in Meta (paused) and on the HR desk
- **Jeremy is back** (`send_message` works; conversation 6491ac15). Round 1: K1 8, K2 8.5, K3 7.5. Applied all his rewrites (cost-of-inaction line in K1, "13 Google ocjena, sve 5 zvjezdica" in all three, card 5 is now a proof card instead of a CTA card, K3 copy and cards 2–4 rewritten). Round 2: all three 8.5.
- **Meta:** ad set `120255160684580195` "HR · Angle R7: vlaga u dječjoj sobi", a paused copy of the R6 ad set (Adv Plus targeting, campaign budget). Ads K1 `120255160723980195`, K2 `120255160731810195`, K3 `120255160732320195`, all paused, Instant Form 2898956873609451.
- Card images went to Meta from Arcads signed URLs (Windsor's upload host is blocked from this session); Meta copies them at creation.
- **Desk:** cards `hr-k1-boja-uz-pod`, `hr-k2-iza-kreveta`, `hr-k3-prije-uredenja`, status review. David is the native-language check. Approving turns on the ad and the R7 ad set.
- Jeremy's follow-ups: real Google review screenshots on the proof card; a real photo of a dark line behind a bed for K2 card 1 when we have one; judge K3 on cost per lead and fatigue, not raw volume.

## Weekly run 6 Dec 2026: batch already built this week, nothing new added
- **Kills in 2026-49:** 0 AU, 0 HR. Nothing to replace.
- **This week's batch was built on 4 Dec** (counts as this run):
  - **HR:** new angle cell R7 (Solution aware × Family, kids'-room rising damp), 3 versions K1–K3, Jeremy 8.5 each, paused in ad set `120255160684580195`, on the HR desk.
  - **AU:** David's 4 Dec instruction replaces the AU recipe: **call ads, no landing pages, Mon–Fri 8am–6pm**. The 5 winning carousels (P2, C7–C10) were rebuilt as call ads (Jeremy 8.5), paused in campaign `120253742625300220`, on the AU desk. The recipe's AU step (HeyGen video + own landing page) is on hold because it conflicts with that instruction.
- **Decision:** no extra creative this week. 8 call/HR cards from 4 Dec are unreviewed; adding more before David reviews them would only pile up. Next week: if the call ads are approved and running, build new AU angles as call ads (static carousels or video, no landing page), and the next HR cell from the Angle Matrix.
- Recipe needs updating: `make-ad` SKILL / PLAN.md still say every AU ad gets a landing page. Flagged to David.
