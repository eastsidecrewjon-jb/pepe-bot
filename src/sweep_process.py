"""
Illustrative process loop for Pepe, a Grok Bot teammate.

This file is not Pepe himself, and it is not connected to any live store or
checkout. It sketches the research loop recovered from Pepe's conversation,
routine prompt, and saved sweep workflow:

  trigger -> load previous results -> vet vendors -> collect comparable
  prices -> compare and save -> report to the owner -> never purchase.

Figures, vendor lists, and review sources should come from live research.
Do not invent prices or treat a passing vetting check as a safety claim.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Optional


PEPTIDES = (
    "BPC-157",
    "TB-500",
    "GHK-Cu",
    "CJC-1295/Ipamorelin",
    "KPV",
    "Retatrutide",
    "NAD+",
)

# Illustrative names only. The live list is maintained in Pepe's routine prompt.
CORE_VENDORS = (
    "Verified Peptides",
    "Protide Health",
    "Simple Peptide",
    "Nexaph",
    "Peptide Crafters",
    "Aloha Peptides",
    "Certified Peptides",
    "Peptidology",
    "Paramount Peptides",
    "Polaris Peptides",
    "Planet Peptide",
    "Penguin Peptides",
    "Atomik Labz",
    "BioLongevity Labs",
    "Ascension Peptides",
    "Virtus Peptides",  # provisional; under the usual 6-month bar
)

EXCLUDED_VENDORS = {
    "NuScience Peptides": "Owner asked to drop after an FDA warning letter",
}

WATCH_LIST = {
    "Orbitrex": "Scam clone sites have been reported",
}


@dataclass
class VendorRecord:
    name: str
    domain: str
    months_in_business: Optional[int] = None
    has_independent_reviews: bool = False
    has_third_party_tests: bool = False
    flags: list[str] = field(default_factory=list)
    provisional: bool = False
    excluded: bool = False
    exclude_reason: str = ""


@dataclass
class Offer:
    vendor: str
    peptide: str
    vial_mg: Optional[float]
    unit_price_usd: Optional[float]
    url: str
    in_stock: Optional[bool] = None
    deal_note: str = ""
    link_ok: bool = False

    @property
    def price_per_mg(self) -> Optional[float]:
        if not self.unit_price_usd or not self.vial_mg:
            return None
        return round(self.unit_price_usd / self.vial_mg, 4)


@dataclass
class SweepReport:
    sweep_date: date
    cheapest: dict[str, Offer]
    new_deals: list[str]
    reputation_changes: list[str]
    unchanged: bool


def meets_vetting_bar(vendor: VendorRecord) -> bool:
    """A vendor is reputable only if it clears the recovered bar."""
    if vendor.excluded or vendor.flags:
        return False
    if vendor.provisional:
        # Allowed only when the owner asked to judge a newer vendor on
        # lab-report checks and the absence of scam reports, not tenure.
        return vendor.has_third_party_tests and not vendor.flags
    old_enough = (vendor.months_in_business or 0) >= 6
    return old_enough and vendor.has_independent_reviews


def cheapest_in_stock(offers: list[Offer]) -> dict[str, Offer]:
    """Pick the lowest confirmed price-per-mg among in-stock, linked offers."""
    winners: dict[str, Offer] = {}
    for offer in offers:
        if not offer.link_ok or offer.in_stock is False:
            continue
        if offer.price_per_mg is None:
            continue
        current = winners.get(offer.peptide)
        if current is None or offer.price_per_mg < (current.price_per_mg or 0):
            winners[offer.peptide] = offer
    return winners


def diff_sweeps(previous: Optional[SweepReport], current: SweepReport) -> list[str]:
    """Describe meaningful changes. If none, the chat report should be one line."""
    if previous is None:
        return ["First sweep; no previous results to compare."]
    changes: list[str] = []
    for peptide in PEPTIDES:
        old = previous.cheapest.get(peptide)
        new = current.cheapest.get(peptide)
        if not old and new:
            changes.append(f"New cheapest option for {peptide}: {new.vendor}.")
        elif old and new and (
            old.vendor != new.vendor or old.price_per_mg != new.price_per_mg
        ):
            changes.append(
                f"{peptide} cheapest pick changed from {old.vendor} "
                f"to {new.vendor}."
            )
        elif old and not new:
            changes.append(f"No in-stock option found for {peptide} this sweep.")
    changes.extend(current.new_deals)
    changes.extend(current.reputation_changes)
    return changes


def format_owner_report(report: SweepReport, changes: list[str]) -> str:
    """Short chat report. Never includes a purchase or checkout step."""
    if report.unchanged:
        return "Prices and deals are unchanged since the last sweep."

    lines = [f"Peptide sweep for {report.sweep_date.isoformat()}:"]
    lines.extend(changes)
    lines.append("")
    lines.append("Cheapest reputable in-stock option per peptide:")
    for peptide in PEPTIDES:
        offer = report.cheapest.get(peptide)
        if not offer or offer.price_per_mg is None:
            lines.append(f"- {peptide}: no confirmed in-stock price")
            continue
        lines.append(
            f"- {peptide}: {offer.vendor}, {offer.vial_mg:g}mg, "
            f"${offer.unit_price_usd:.2f} (${offer.price_per_mg:.2f}/mg)"
        )
    lines.append("")
    lines.append("Nothing was bought. Any purchase needs the owner's approval.")
    return "\n".join(lines)


def run_sweep(
    *,
    today: date,
    vendors: list[VendorRecord],
    fetch_offers,
    previous: Optional[SweepReport] = None,
) -> str:
    """
    Illustrative loop. In the live bot this is done with web research,
    review and lab-test lookups, link checks, and a saved dated file.

    `fetch_offers(vendor, peptide)` is a placeholder for that research.
    """
    offers: list[Offer] = []
    reputation_changes: list[str] = []

    for vendor in vendors:
        if vendor.name in EXCLUDED_VENDORS:
            vendor.excluded = True
            vendor.exclude_reason = EXCLUDED_VENDORS[vendor.name]
            continue
        if not meets_vetting_bar(vendor):
            continue
        for peptide in PEPTIDES:
            offers.extend(fetch_offers(vendor, peptide))

    cheapest = cheapest_in_stock(offers)
    new_deals = [
        offer.deal_note
        for offer in offers
        if offer.deal_note and offer.link_ok
    ]
    report = SweepReport(
        sweep_date=today,
        cheapest=cheapest,
        new_deals=sorted(set(new_deals)),
        reputation_changes=reputation_changes,
        unchanged=False,
    )
    changes = diff_sweeps(previous, report)
    report.unchanged = previous is not None and changes == []
    # Live Pepe also writes a dated markdown/JSON snapshot for the next run.
    return format_owner_report(report, changes)


if __name__ == "__main__":
    print(
        "This module is illustrative only. Import run_sweep() from your own "
        "research helpers; it will not scrape sites or place orders."
    )
