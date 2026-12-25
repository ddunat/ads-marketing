# Follow-up bot: lead → booked

Use when leads are reached once and then dropped.

## The rule

An open lead gets **four human attempts over seven days** unless they book, decline or opt out.

| Attempt | When | How |
|---|---|---|
| 1 | Within the hour | Call |
| 2 | Next working day, other half of the day | Call, then WhatsApp or SMS if no answer |
| 3 | Day 3 | Call |
| 4 | Day 7 | Message that closes the file politely |

Log the outcome every time: booked, not now (with a date), wrong fit, no answer. After attempt 4,
close the lead with a reason, so the open list only holds people someone will call.

## Each morning

1. Pull fresh data and run `funnel.py --call-list`, written outside the repository.
2. Remove do-not-contact and opt-outs.
3. Order: leads due attempt 2 today first, then day 3, day 7, then the backlog, newest first.
4. Give the caller no more than they can finish that day.

## Measures

- Leading: share of yesterday's unreached leads that got a second attempt today. Target 90%.
- Paired quality: bookings per 100 leads called, and opt-outs per 100.
- Outcome: booked jobs per 100 paid leads.

**Trial first.** Split the backlog by odd and even phone number. Call one half for two weeks and
compare bookings. This shows whether persistence creates jobs or winners simply answer more.

## Wording

Ask a native speaker to check the Croatian before first use.

**HR call:** Dobar dan, ovdje [ime] iz tvrtke DC Inspect. Javili ste nam se zbog curenja ili vlage.
Je li problem još uvijek prisutan? … Gdje se nekretnina nalazi? … Možemo doći [dan] u [vrijeme].
Odgovara li vam?

**HR message, attempt 2:** Dobar dan [ime], zvali smo vas u vezi upita o curenju. Je li problem još
prisutan? Pošaljite nam adresu i fotografiju pa ćemo vam javiti cijenu i prvi slobodan termin.

**HR message, attempt 4:** Dobar dan [ime], nismo vas uspjeli dobiti pa ćemo zatvoriti upit. Ako
vam pregled još treba, samo odgovorite na ovu poruku. Lijep pozdrav, DC Inspect

**AU call:** Hi [name], it's [caller] from DC Building Inspectors. You asked about an inspection.
Which property is it, and when does your cooling-off period or finance clause end? … I can get an
inspector there [day]. Shall I lock that in?

**AU message, attempt 2:** Hi [name], [caller] from DC Building Inspectors. I tried to call about
your inspection. Send me the address and your deadline and I'll reply with a price and the first
available time.

**AU message, attempt 4:** Hi [name], I haven't been able to reach you, so I'll close this enquiry.
If you still need the inspection, reply here and I'll book it in.

Drafts only. David approves before anything is sent or automated.
