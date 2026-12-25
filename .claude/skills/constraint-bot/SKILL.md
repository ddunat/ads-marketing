---
name: constraint-bot
description: Finds the single constraint holding back DC Building Inspectors in Australia (AU) and Croatia (HR), using The Goal, High Output Management and The Algorithm on live finance, marketing, sales and calendar data, then sets the one task to fix. Use when David asks "what should I fix", "what's the bottleneck", "what's holding us back", "run the constraint bot", "where is the business stuck", "should I spend more on ads", or wants a weekly or monthly business review of AU, HR or both.
---

# Constraint bot

Answer one question per country: **what specific task is limiting throughput right now, and
what is the one thing to do about it?** One constraint, not a list of improvements.

Read `references/method.md` (the three books as working rules) and `references/data-map.md`
(where the numbers are and how they mislead) before the first pull.

## Run

1. **Pull** the last 90 days and the 90 before, for each country, using `data-map.md`.
   If a source is missing or signed out, say so in the report and carry on. Never fill a gap
   with a guess.
2. **Run the funnel maths:** `scripts/funnel.py` (usage in its header). Clear every
   `! bulk load` warning first: an import looks like a sales boom.
3. **Lay out the chain** with a number at every step:
   ad spend → lead → human contact → repeat contact → booked → inspected → invoiced → paid.
4. **Name a candidate:** the step where work piles up in front and the step after it is starved.
5. **Try to prove yourself wrong.** All four tests are required:
   - *Next step full?* If inspectors are booked solid, more bookings add nothing, and
     inspectors are the constraint. Check booking lead time and jobs per day.
   - *Did feeding it work before?* If leads rose and jobs did not, leads are not the constraint.
   - *Is it the recording?* Stale stages, changed habits and imports all fake a drop.
     Match calendar jobs and invoices back to leads.
   - *Is it the mix?* Compare win rate by source before blaming the sales process.
6. **Choose the task.** It must name who does it, how often, and the number that shows it worked.
   "Improve follow-up" fails. "Second call to every open lead by noon next day" passes.
7. **Run the five steps** of The Algorithm on that task, in order. Automation comes last.
8. **Pair the measure** with a quality check so the fix cannot be gamed.
9. **Say what the next constraint will be** once this one moves.

## Report

For each country: the constraint in one sentence; the evidence; the test that nearly changed your
mind; the task, owner, measure and paired measure; what to stop doing; confidence and what
would raise it; the next constraint. Then one line choosing which country to fix first.

- Money in local currency: AUD for AU, EUR for HR. Never add them together.
- Separate what the data shows from what you infer.
- If last run's constraint has not moved, say so and stay on it. Do not find a new one for variety.

## Fix bots

Once the constraint is named, use the matching fix. Only the current constraint gets one.

| Constraint | Fix |
|---|---|
| Lead → booked | `references/follow-up-bot.md`; list from `funnel.py --call-list` |
| Quote → accepted, or stale CRM records | the `crm-caretaker` skill |
| Paid leads of poor quality | the daily keyword routine, `ads-keyword-routine-prompt.md` |
| Inspector days | group jobs by area, raise price on the fullest days, then add a day of cover |
| Report turnaround | the `inspection-report-qa` skill |
| Invoiced → paid | overdue list from Xero, oldest first, drafted for David to send |

## Limits

- **Read and recommend only.** Do not change ad spend, message clients or edit the CRM without
  David approving that specific action.
- **This repository is public.** Never commit exports, call lists, client details or financial
  figures. Reports go in a private artifact; call lists go straight to David.
