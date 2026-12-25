#!/usr/bin/env python3
"""Constraint-bot funnel maths. Reads CRM exports, prints throughput and follow-up depth.

  funnel.py --opps opps.json --convs c1.json c2.json --start 2026-09-26 --end 2026-12-25
            [--prior-start 2026-06-27 --prior-end 2026-09-25] [--paid-source "Meta Ads"]
            [--calendar cal1.json ...] [--call-list out.csv --max-age 45]

Exports are Windsor get_data results ({"data":[...]}). The call list holds personal data:
write it outside the repository and never commit it.
"""
import argparse, collections as C, csv, json, re, statistics as T
from datetime import datetime, timedelta

def rows(path):
    d = json.load(open(path))
    return d if isinstance(d, list) else d.get("data") or d.get("result") or d.get("events") or []
def ts(s): return datetime.fromisoformat(s.replace("Z", "")[:19])
def digits(s): return re.sub(r"\D", "", s or "")[-8:]
def pct(a, b): return f"{100*a/b:.0f}%" if b else "n/a"

def bulk_days(opps):
    """Days on which one source created far more records than normal: imports, not demand."""
    by = C.defaultdict(C.Counter)
    for r in opps: by[r.get("opportunity_source")][r["opportunity_created_at"][:10]] += 1
    out = set()
    for src, days in by.items():
        mid = T.median(days.values())
        out |= {(src, d) for d, n in days.items() if n >= 30 and n > 5 * mid}
    return out

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--opps", required=True); a.add_argument("--convs", nargs="*", default=[])
    a.add_argument("--calendar", nargs="*", default=[])
    a.add_argument("--start", required=True); a.add_argument("--end", required=True)
    a.add_argument("--prior-start"); a.add_argument("--prior-end")
    a.add_argument("--paid-source"); a.add_argument("--call-list"); a.add_argument("--max-age", type=int, default=45)
    a = a.parse_args()
    opps = list({r["opportunity_id"]: r for r in rows(a.opps)}.values())
    conv = {}
    for f in a.convs:
        for r in rows(f):
            k = r["conversation_contact_id"]
            if k not in conv or r["conversation_last_message_date"] > conv[k]["conversation_last_message_date"]: conv[k] = r
    imports = bulk_days(opps)
    for s, d in sorted(imports, key=str):
        n = sum((r.get("opportunity_source"), r["opportunity_created_at"][:10]) == (s, d) for r in opps)
        print(f"! bulk load: {n} records, source={s}, {d} (excluded from period totals, check by hand)")
    def window(s, e): return [r for r in opps if s <= r["opportunity_created_at"][:10] <= e
                              and (r.get("opportunity_source"), r["opportunity_created_at"][:10]) not in imports]
    def summary(label, w):
        st = C.Counter(r["opportunity_status"] for r in w)
        val = sum(r["opportunity_monetary_value"] or 0 for r in w if r["opportunity_status"] == "won")
        print(f"\n{label}: {len(w)} leads, {st['won']} won ({pct(st['won'], len(w))}), won value {val:,.0f}, {dict(st)}")
        src = C.defaultdict(C.Counter)
        for r in w: src[(r.get("opportunity_source") or "none").strip().lower()][r["opportunity_status"]] += 1
        for k, c in sorted(src.items(), key=lambda x: -sum(x[1].values()))[:10]:
            print(f"   {k[:40]:40} {sum(c.values()):5} leads  {c['won']:4} won  {pct(c['won'], sum(c.values()))}")
    if a.prior_start: summary("PRIOR", window(a.prior_start, a.prior_end))
    cur = window(a.start, a.end); summary("CURRENT", cur)

    def last_touch(r):
        m = (conv.get(r["opportunity_contact_id"]) or {}).get("conversation_last_manual_message_date")
        return ts(m) if m else None
    if conv:
        print("\nFOLLOW-UP DEPTH: hours from lead created to the LAST non-automated message")
        pop = [r for r in cur if not a.paid_source or r.get("opportunity_source") == a.paid_source]
        for s in ("won", "lost", "abandoned", "open"):
            q = [r for r in pop if r["opportunity_status"] == s]
            g = [(last_touch(r) - ts(r["opportunity_created_at"])).total_seconds() / 3600 for r in q if last_touch(r)]
            if g: print(f"   {s:10} n={len(q):4} median {T.median(g):6.1f}h   touched after day one: {sum(x >= 24 for x in g)} ({pct(sum(x >= 24 for x in g), len(g))})")
    booked = set()
    for f in a.calendar:
        for e in rows(f):
            t = f"{e.get('summary','')} {e.get('description','')}"
            booked |= {digits(x) for x in re.findall(r"[\d+][\d /\-]{7,}\d", t)} | {x.lower() for x in re.findall(r"[\w.\-+]+@[\w.\-]+", t)}
    if a.call_list:
        end = ts(a.end + "T23:59:59")
        won = {digits(r["opportunity_contact_phone"]) for r in opps if r["opportunity_status"] == "won"} - {""}
        out, seen = [], set()
        for r in sorted(cur, key=lambda r: r["opportunity_created_at"], reverse=True):
            ph, em = digits(r["opportunity_contact_phone"]), (r["opportunity_contact_email"] or "").lower()
            t = last_touch(r)
            if (r["opportunity_status"] != "open" or not ph or ph in seen or ph in won or ph in booked or em in booked
                or (a.paid_source and r.get("opportunity_source") != a.paid_source)
                or end - ts(r["opportunity_created_at"]) > timedelta(days=a.max_age) or (t and end - t < timedelta(days=2))): continue
            seen.add(ph)
            out.append([r["opportunity_created_at"][:10], r["opportunity_name"], r["opportunity_contact_phone"], em, t.date() if t else "never"])
        with open(a.call_list, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f); w.writerow(["lead_date", "name", "phone", "email", "last_human_touch", "attempt_2", "attempt_3", "attempt_4", "outcome"]); w.writerows(out)
        print(f"\nCALL LIST: {len(out)} open leads, not booked or won, untouched 2+ days")
main()
