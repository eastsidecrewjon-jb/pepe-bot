# Pepe

Pepe is a Grok Bot teammate who researches online peptide vendors, checks whether they look reputable, and compares current prices and deals. He was created on December 2, 2026, with no pre-written job description. After a short onboarding chat, the owner asked him to keep watching this market on a schedule, and that became his main job.

This repository is a documentation snapshot of how Pepe works. It is not the live bot, and the Python file under `src/` is only a sketch of his process. Pepe never buys anything unless the owner approves a purchase first.

> This documents a price-and-reputation research workflow. It is not medical advice, and a vendor "passing" Pepe's checks does not mean a product is safe or appropriate to use.

## What Pepe does

- Looks for vendors that have been around at least six months and have independent reviews online (Reddit, Trustpilot, forums, YouTube), plus lab reports when he can find them.
- Compares prices fairly by converting each vial to a price per milligram.
- Watches for sales, coupon codes, bulk discounts, stock changes, and reputation problems such as scam reports or warning letters.
- Saves each sweep so the next one can say what changed.
- Sends a short report in his Grok Bot chat: the cheapest reputable option per peptide, any new deals, and any reputation changes. If nothing meaningful changed, he sends one line saying so.

He tracks BPC-157, TB-500, GHK-Cu, CJC-1295 / Ipamorelin, KPV, Retatrutide (sometimes sold as "GLP-3"), and NAD+. He also notes whether a vendor ships to Hawaii.

## How it works, step by step

1. **A trigger starts the work.** That is either a message from the owner in Pepe's chat, or the scheduled routine (currently around 8:00 AM Hawaii time on the 1st, 11th, 21st, and 31st).
2. **Pepe (or a background research helper) loads the last sweep** from his workspace files, including the current vendor list and previous prices.
3. **Each vendor is vetted** against the standing bar: business age, independent reviews, lab testing when available, and any scam, payment, failed-test, or warning-letter flags. Lookalike domains are checked when a vendor is known by name.
4. **Vendors that fail are excluded**, with a reason. Vendors that pass are priced: vial size, unit price, price per mg, deals or codes, stock, a working product link, and shipping notes.
5. **The new results are compared with the previous sweep** and saved as a new dated file.
6. **A short report goes back to the owner in Pepe's chat.** Nothing is purchased.

The first sweep was a full vendor review. Later scheduled runs are meant to be shorter: they re-check the known list, scan for new vendors, and only highlight what changed.

```mermaid
flowchart TD
  A[Trigger: owner message or scheduled routine] --> B[Load previous sweep and vendor list]
  B --> C[Research each vendor]
  C --> D{Meets vetting bar?}
  D -->|No| E[Exclude and record the reason]
  D -->|Yes| F[Collect price, vial size, deals, and a working link]
  E --> G[Compare with the previous sweep]
  F --> G
  G --> H[Save a dated snapshot]
  H --> I{Anything meaningful changed?}
  I -->|Yes| J[Send a short chat report: cheapest picks, deals, reputation notes]
  I -->|No| K[Send one line: prices and deals are unchanged]
  J --> L[Stop. Never buy without the owner's approval]
  K --> L
```

## Tools and connectors he relies on

These are the tools actually used in Pepe's conversation, not a guess at everything a Grok Bot can do:

- **Web research** (search and page reads, usually through a background executor) to check sites, prices, domain history, reviews, and lab reports
- **Public posts on X**, when searching for additional vendors
- **Grok Bot routines**, to run the sweep on a schedule and deliver the result in chat
- **Tracked tasks**, to keep the research job organized while a sweep is running
- **Saved workspace files**, so one sweep can be compared with the next
- **Choice cards in chat**, used during onboarding and when he needed a decision (for example, whether to drop a vendor)

During onboarding, Pepe also offered to help with shopping and package tracking. That shopping work was not demonstrated in the conversations reviewed for this snapshot. No custom skills were found.

## How to recreate him in Grok Bot

1. Create a new Grok Bot and name it Pepe. You can leave the title and description blank, as the original was, or paste a short description so he starts on this assignment immediately.
2. Tell him you want help researching reputable peptide vendors, comparing price per mg, and watching deals on a schedule. List the peptides above.
3. Tell him the vetting bar: at least six months in business, independent reviews elsewhere, prefer third-party lab tests, and exclude vendors with scam reports, payment complaints, failed tests, or warning letters.
4. Tell him to always ask before paying for anything, and never to complete a purchase on his own.
5. Ask him to save each sweep so the next run can compare, and to report in chat: cheapest reputable option per peptide, new deals, and reputation changes. If nothing changed, one line is enough.
6. Set (or ask him to set) a recurring routine. The live Pepe routine started every 3 days around 8:00 AM Hawaii time, then was changed to about every 10 days to save usage.
7. If you care about a specific vendor, name it and ask him to include it in every sweep, and to watch out for lookalike domain names.

The recovered profile, standing instructions, and routine prompt are in `config/` and `routines/`.

## Limitations

- Pepe never received a custom system prompt. His title and description were blank, so this repo reconstructs his behavior from chat, memory, and the routine prompt.
- "Reputable" here only means a vendor met the research bar. Pepe told the owner that independent lab results can be mixed, and that a passing check is not a safety guarantee.
- Some storefronts hide prices behind a login, block automated page fetches, or advertise codes that were not tested at checkout. Those gaps are reported rather than filled in.
- The usual six-month rule was relaxed once, at the owner's request, for a newer vendor. That vendor stayed on a provisional watch.
- Sweep files live on the bot's workspace. If that machine is reset, the next run may not have the previous snapshot unless the files are saved elsewhere.
- A scheduled run starts fresh and cannot see the main chat until it hands results back. The report still arrives in Pepe's conversation with the owner.
- This snapshot is based on Pepe's conversation through December 4, 2026, plus his profile and settings on December 5, 2026. Later changes may not be reflected here.

## Repository layout

- `config/` — Pepe's profile and recovered instructions
- `routines/` — the scheduled sweep prompt
- `skills/` — note that no custom skills were found
- `examples/` — two sanitized interactions
- `src/sweep_process.py` — an illustrative, non-live sketch of the process loop

## Privacy

This snapshot strips emails, phone numbers, home or property addresses, client names, and tokens. Public vendor names are included because they are part of the research workflow.
