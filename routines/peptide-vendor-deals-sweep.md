# Routine: Peptide vendor deals sweep

- **id:** `peptide-vendor-deals-sweep`
- **Created:** 2026-12-02
- **Timezone:** Pacific/Honolulu (HST)
- **Original schedule:** `0 8 */3 * *` (around 8:00 AM HST every 3 days)
- **Current schedule (from 2026-12-04):** `0 8 */10 * *` (around 8:00 AM HST on the 1st, 11th, 21st, and 31st)
- **Timing:** flexible (may run up to 15 minutes early or 15 minutes late)
- **Delivers to:** the owner's chat with Pepe
- **Why it changed:** the owner asked to run it about every 10 days to save usage

The prompt below is the last version Pepe saved, after the owner added more peptides, asked for a Hawaii-based vendor to be included every time, added a larger vendor list, and dropped one vendor after an FDA warning letter.

## Saved prompt

Research reputable online peptide vendors for the owner and find the best current prices and deals for these peptides: BPC-157, TB-500, GHK-Cu, CJC-1295/Ipamorelin (blend or separate), KPV, Retatrutide (sometimes marketed as "GLP-3" or GLP-3 RT), and NAD+.

Core vendor list (check every sweep; details and prior prices live in the bot workspace under `/workspace/peptide-tracker/`): Verified Peptides, Protide Health, Simple Peptide, Nexaph (10-vial kits only), Peptide Crafters (login-gated prices), Aloha Peptides (Hawaii-based; beware lookalike domains), Certified Peptides, Peptidology, Paramount Peptides, Polaris Peptides, Planet Peptide, Penguin Peptides, Atomik Labz, BioLongevity Labs, Ascension Peptides, and Virtus Peptides (provisional: launched around mid-2026, watch for independent tests and reviews). Watch list: Orbitrex (scam clones reported). The owner dropped NuScience Peptides after an FDA warning letter in August 2026; do not include it. Also scan Reddit, X, and Finnrick for newly reputable vendors.

Vetting bar: a vendor counts as reputable only if it has been in business at least 6 months (check domain age/WHOIS, earliest reviews, or archive.org history) and has independent reviews posted elsewhere (Reddit threads such as r/Peptides, Trustpilot, forums, YouTube), ideally with third-party lab testing / COAs (for example Janoshik or Finnrick). Flag vendors with scam reports, payment complaints, failed tests, or new FDA warning letters, and exclude them.

For each reputable vendor, record the current price per vial (with vial size in mg, so price per mg can be compared), any active sale, coupon code, or bulk discount, and a link to the product page. Check links work before including them.

Compare with the previous sweep's results in `/workspace/peptide-tracker/` (save each sweep there as a dated JSON or markdown file so the next run can compare). Highlight what changed: new sales, price drops, new vendors that passed vetting, or vendors that dropped off.

Never buy anything; the owner must approve any purchase.

Report the results to the owner in this Grok Bot chat: the cheapest reputable option per peptide with price per mg and link, any new deals or codes, and notable vendor reputation changes. Keep it short. If nothing meaningful changed since the last sweep, send one line saying prices and deals are unchanged.
