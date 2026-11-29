# Google Ads Keyword Plan — Dr. Smile Dental Group

Built from: live GA4 data (property `446120868`, 365d), `research.md`,
live production site crawl (`doctorsmileonline.com`), and the existing
Google Ads account structure (via `sessionGoogleAdsCampaignName`).

Date: 2026-08-30

---

## 1. Demand snapshot (GA4, last 365 days)

**Real human traffic** (Turkish referral-bot spam excluded — see caveats):

| Channel | Sessions | Note |
|---|---|---|
| Paid Search | 12,916 | ~1,000–1,500/mo, stable since Oct 2025 |
| Direct | 13,743 | |
| Organic Search | 4,017 | |

**Conversions (all events, incl. non-campaign-tagged):**
- `Phone tel: link click` — **1,254** (the #1 lead action)
- `Call Now Button Track` — **1,107**
- `form_start` — **1,175**
- `generate_lead` — 27 · `form_submit` — 8

**Campaign-attributed conversions (the ones you can trust today):**
- `form_start`: San Pedro **222**, Lomita **192**, Torrance **111**, Affordable **104**, All Location **75**, NewPort **57**
- `tel click`: San Pedro, Lomita, Torrance, All Location all double-digit**

**Top landing pages that actually generate calls** (tel clicks by page):
`/dentist-san-pedro` 195 · `/dentist-lomita` 167 · `/torrance` 41 · `/contact` 36 — the per-city dentist pages are your best closers.

**Devices (real, non-bot):** calls/forms skew **mobile** → mobile-first ad copy + location extensions + call extension mandatory.

### Data caveats (read before acting)
1. **~90% of sessions are Turkish referral spam** (Istanbul/Ankara/Izmir; 261k of 290k sessions). It pollutes every report. Filter `language = en OR es` in GA4 or add a spam exclusion. This also suggests **`/pain-tramadol/` (the Pharma SEO-spam page from research.md) should be removed** — it's a spam beacon and a compliance risk.
2. **Most conversion events show `(not set)` for campaign** (~70% of tel clicks, ~34% of form_starts) → your GA4↔Google Ads link / auto-tagging is incomplete. Check: GAds account link in GA4 Admin, auto-tagging on, and conversion source (GAds vs GA4) for the call events.
3. **Historical landing paths `/torrance/`, `/newport/`, `/book-an-appointment/` are now 404 on production** — the WP theme changed. Use only the verified 200 URLs in §4.

---

## 1b. 2026 market research — does this plan hold up? (DuckDuckGo, Aug 2026)

Live-web validation of the plan's bets, with sources:

| Plan assumption | Market data (2026) | Verdict |
|---|---|---|
| Implants/All-on-4 are the highest-value keywords | Implant CPC **$10–18**, veneers $6–10, Invisalign $5–9; avg dental CPC $7–15 (roa-marketing.com, WordStream/medflowx) | ✅ — implants justify the biggest bids |
| Full-mouth/All-on-4 is a real niche | All-on-4 = highest-value dental segment, **$20k–40k cases**, patients 55+, **3–12 month consideration cycle** (dentiza.com) | ✅ but see Seniors caveat |
| Broad match is leaking money | Practices waste spend on price shoppers, insurance seekers, tire kickers; $150–300/click in hot markets → 1 consult per 15 leads (studioclose.com) | ✅ — plan's fix (exact+phrase, negatives) is the standard cure |
| Pause/downgrade Performance Max | **Search outperforms PMax for lead gen 84% of the time** (nav43.com) | ✅ — pause PMax first |
| **Seniors ad group** | Generic senior ad spend yields **sub-1% conversion**; needs specialized/multi-touch approach, not raw keywords (chairfull.org) | ⚠️ keywords alone won't convert — add dedicated landing page + nurture before spending here |
| **"Affordable" keywords** | High-ticket playbook: don't market a $4,000–6,000 implant case like teeth whitening; budget shoppers rarely become implant cases (studioclose.com, slash-media.com) | ⚠️ cap/reframe the Affordable campaign toward general dentistry + financing, not implants |
| $175–750 cost/lead typical | Dental CPL from search $175–750 at 2–4% CTR→lead; qualified implant consults $400–800 (resultcalls.com) | ✅ — plan's conversion events (tel + form ~2.4k/yr) are the right things to optimize |

**Big gap the research uncovered — Local Services Ads (LSA).**
Dental LSA (Google's pay-per-lead, Google Screened badge product) runs **$30–120/lead** vs
$175–750 from search ads, and LSA is **migrating INTO the Google Ads interface in 2026**
(badge rename) — highprioritymarketing.com, resultcalls.com. This is likely cheaper than
any Search campaign you run for general/urgent dentistry. **Add Google Screened/LSA as a
parallel channel** (see Action list) — don't let search ads be the only spend.

## 2. Existing account — what's working vs. broken

**Structure (current campaigns by sessions):**
| Campaign | Sessions | Verdict |
|---|---|---|
| Leads-Search-San Pedro-08/10/25 | 4,720 | ✅ strongest, keep |
| Leads-Search-Lomita-08/10/25 | 3,491 | ✅ strongest, keep |
| Leads-Search-18.12.26 (NewPort) | 1,267 | keep, add non-brand terms |
| Leads-Search-All Location-07.01.26 | 990 | keep (generic/dentist-near-me) |
| Leads-Torrance \| 22 Jan,2026 | 970 | keep, lift budget |
| Leads-Search-Affordable-07.05.26 | 579 | keep, but reframe: budget-shoppers rarely buy implants (research) — point it at general dentistry + financing, cap spend, watch implant-term leakage |
| Performance Max_27/06/25 | 269 | ⚠️ pause or re-scope (weak, duplicating search) |
| Leads-Search-Torrance-Weekend | 116 | keep (schedule) |

**Proven ad groups** (by tel clicks): `All on 4` (86), `Dentist` (59), `Full Mouth` (~41), `Best & Cost` (~79 combined), `Dental Implants` (40), `Veneers`, `Invisalign`, `cosmetic dentistry`.

**The one big problem — broad match is leaking spend.** Actual queries hitting the account include:
- Giveaway/trial seekers: *"dental implant trials near me" (109), "get paid to get dental implants", "paid dental implant trial", "$1500 for dental implants participation", "free dental implants", "dental implant study near me", "$150 dental implants", "no cost dental implants", "ssi dental implants", "apply for dental grant"*
- Wrong product: *"dental clips for missing teeth", "clip in teeth", "invisible dentures", "dental clips near me"*
- Form-fragments/typos: `"[full set dental implants]"`, *"dentist near me me"*
- Off-target geo/language: *"dental implants california"*, *"implantes dentales gratis"*

Fix = §4 negatives + switch leaky ad groups from broad to **exact + phrase**.

---

## 3. Recommended NEW campaign (Search, high-intent)

Use the existing city-campaign pattern. Either launch this as **"Leads-Search-Services-<date>"** and let city campaigns keep non-brand terms of their own, or bolt these ad groups onto the matching city campaign. Philadelphia-of-approach: **one ad group per service theme, city keywords inside each.**

### Ad Group 1 — Dental Implants (core, biggest proven demand)
**Final URL:** `https://doctorsmileonline.com/oral-surgery/`
Exact: dental implants near me · dental implants san pedro · dental implants lomita · dental implants torrance · dental implants newport beach · cost of dental implants · affordable dental implants · dental implant specialist near me · dental implant clinic near me · dental implants cheap
Phrase: "dental implants" (geo-constrained via location targeting) · "dental implants near me" · "dental implants san pedro" · "dental implants lomita" · "dental implants torrance" · "dental implants newport" · "cost of dental implants" · "porcelain dental implants" · "single tooth implant" · "dental implant cost" · "implant dentist"
Negative candidates here: trial, study, grant, get paid, free, clip, denture(s)

### Ad Group 2 — All-on-4 / Full Mouth / Teeth-in-a-Day
**Final URL:** `https://doctorsmileonline.com/all-on-four-prosthetics/`
Exact: all on 4 implants · all on 4 dental implants · all on 4 dental implants near me · full mouth dental implants · full mouth dental implants near me · full dental implants in one day · full set dental implants · same day dental implants · teeth in a day · all on 4 newport beach · full mouth implants
Phrase: "all on 4" · "all on 4 implants" · "full mouth dental implants" · "full mouth implants" · "implants in one day" · "teeth in a day" · "all on four dental implants" · "full dental implants" · "all on 4 torrance"

### Ad Group 3 — Seniors / Over-60 Implants *(proven converting niche — top query "full mouth dental implants for seniors near me" produced 10 phone clicks)*

> **Research caveat (chairfull.org):** generic senior digital spend converts sub-1%; seniors for
> All-on-4 are a 3–12 month decision. Do NOT judge this ad group on 30-day CPL. Pair it with a
> dedicated "All-on-4 for seniors" landing page (before/after, pricing, financing, retiree-focused copy)
> and a follow-up/nurture touchpoint (call-back, email, brochure) — otherwise the clicks won't close.
**Final URL:** `https://doctorsmileonline.com/oral-surgery/`
Exact: dental implants for seniors near me · dental implants for seniors · dental implants for elderly · implants for seniors
Phrase: "dental implants for seniors" · "implants for elderly patients" · "dental implants for over 60" · "permanent dental implants for seniors" · "full mouth dental implants for seniors"

### Ad Group 4 — Cosmetic / Veneers / Whitening
**Final URL:** `https://doctorsmileonline.com/cosmetic-care/`
Exact: cosmetic dentist near me · cosmetic dentist san pedro · cosmetic dentist lomita · cosmetic dentist torrance · cosmetic dentist newport beach · best cosmetic dentist near me · veneers near me · porcelain veneers · teeth whitening near me · teeth whitening san pedro
Phrase: "cosmetic dentist" · "porcelain veneers" · "dental veneers" · "teeth whitening" · "smile makeover" · "affordable smile makeover" · "same day cosmetic dentistry"

### Ad Group 5 — Invisalign / Orthodontics
**Final URL:** `https://doctorsmileonline.com/dental-invisalign-treatment/`
Exact: invisalign near me · invisalign dentist near me · invisalign san pedro · invisalign torrance · invisalign lomita · invisalign newport beach · invisalign treatment · teeth straightening near me
Phrase: "invisalign" · "invisalign dentist" · "invisalign cost" · "clear braces" · "teeth straightening"

### Ad Group 6 — Oral Surgery / Tooth Extraction / Emergency
**Final URL:** `https://doctorsmileonline.com/oral-surgery/`
Exact: oral surgeon near me · oral surgeon san pedro · wisdom tooth removal near me · tooth extraction near me · same day dentist near me · emergency dentist san pedro · emergency dentist torrance
Phrase: "oral surgeon" · "oral surgery" · "wisdom tooth removal" · "tooth extraction" · "emergency dentist" · "emergency chipped tooth repair"

### Optional: Spanish Ad Group
**Final URL:** `https://doctorsmileonline.com/es/servicios/` (verify 200 first)
Exact: dentista cerca de mi · implantes dentales cerca de mi · implantes dentales · dentista en [city] (via ES city pages)
⚠️ Do **not** target *"implantes dentales gratis"* — add as negative.

---

## 4. Negative keywords (critical for every campaign)

Without these, the current account keeps buying the leaked clicks:

**Trial/free/study scavengers:**
trial(s), study, clinical trial, get paid, paid to, free, no cost, no fee, grant, charity, charities, assistance, $150, $1500, reimbursement, stipend, research, volunteers needed, low income, medicaid, ssi

> ⚠️ Do **NOT** negative "cost"/"affordable" ("cost of dental implants" = your #1 keyword; "affordable" is its own campaign).

**Wrong product (denture/partial seekers → not implant buyers):**
denture(s), partial, clip(s), snap on smile, flipper, false teeth, removable, bridge, invisalign teeth straightening alternative (keep — it's yours)

**Competitor / brand / non-patient intents:**
western dental, aspen dental, castle dental, smile direct, byte, candid, uvidental, drsmiledental, progressive dental, jobs, salary, school, college, license, ce course, hiring

> Market-confirmed: "assistant, school, jobs, salary" are classic dentist-account wastes (resultcalls.com).

**Off-target geo:**
california alone (no CA-wide page), chicago, texas, florida, new york, london, las vegas, remote, online

**Typo/format:**
any keyword literally containing `[` `]` `"` `  ` (double space) — purge the fragment imports.

**Language misuse:** use exact/negative "gratis", "barato" unless running the Spanish ad group.

**Match-type rule going forward:** exact + phrase only for new ad groups; keep broad ONLY on the "Affordable" and "All Location" campaigns where you've applied §4 negatives and are monitoring search-terms weekly.

---

## 5. Action list (order matters)

1. **Purge leaky queries:** add §4 negatives to all 8 campaigns; export search terms report, pause any keyword whose query matched trial/free/denture intent.
2. **Pause or re-scope Performance Max** (weak volume, 8+5+1 conv, duplicative) → move budget to San Pedro/Lomita/Torrance search.
3. **Add Local Services Ads / Google Screened** for the 5 cities (El Segundo, Lomita, San Pedro, Torrance, Newport Beach — general + urgent dentistry). At $30–120/lead vs $175–750 search CPL it likely out-earns everything here. It now lives inside the Ads interface (2026 migration). Requires Google Screened verification (licenses, insurance, reviews).
3. **Add the Seniors ad group** — best converting niche you have no dedicated ad group for.
4. **Fix GA4↔Ads attribution** (see caveat 2) so phone calls count as GAds conversions; keep `Phone tel: link click` + `Call Now Button Track` + `form_start` as the primary conversions.
5. **Landing pages:** route implants/All-on-4 → `/oral-surgery/` or `/all-on-four-prosthetics/`; cosmetic → `/cosmetic-care/`; Invisalign → `/dental-invisalign-treatment/`; per-city → `/dentist-<city>/`. Fix the 404s: `/torrance/`, `/newport/`, `/book-an-appointment/` need 301 redirects to their current equivalents.
6. **Mobile:** +20% mobile bid modifier (calls skew mobile); enable call + location extensions, sitelinks to `/financing/` and `/contact/`.
7. **Remove `/pain-tramadol/`** from the site (pharma-SEO spam; research.md flag).

---

## 6. Verified 200 landing URLs (production, 2026-08-30)

| Ad group | Final URL |
|---|---|
| Dental Implants / Seniors / Oral Surgery | https://doctorsmileonline.com/oral-surgery/ |
| All-on-4 / Full Mouth | https://doctorsmileonline.com/all-on-four-prosthetics/ |
| Cosmetic / Veneers / Whitening | https://doctorsmileonline.com/cosmetic-care/ |
| Invisalign | https://doctorsmileonline.com/dental-invisalign-treatment/ |
| City pages (per-city campaigns) | https://doctorsmileonline.com/dentist-san-pedro/ · /dentist-lomita/ · /dentist-torrance/ · /dentist-newport/ |
| Generic / near-me | https://doctorsmileonline.com/contact/ · /cta-form/ · /financing/ |

(`/invisalign/` 301s to a blog post; `/dental-veneers/` and `/sedation/` 301 elsewhere — do not use as final URLs.)
