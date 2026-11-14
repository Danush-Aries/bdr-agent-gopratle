"""Orchestrator: run the full BDR enrichment pipeline for one lead."""
from __future__ import annotations

import sys

from ai_pitch import generate_ai_pitch
from outreach import schedule_outreach
from pitch import generate_pitch
from research import find_lead
from sheets import log_result, read_pending_leads


def run_pipeline(company: str, city: str, use_ai: bool = True) -> None:
    print("=" * 60)
    print("BDR Lead Enrichment & Outreach Agent — GoPratle")
    print(f"Company: {company} | City: {city}")
    print("=" * 60)

    # 1. Research lead
    print("\n[1/4] Researching lead...")
    lead = find_lead(company, city)
    print(f"      Found: {lead.get('name')} — {lead.get('role')}")
    print(f"      Contact: {lead.get('contact')}")
    print(f"      Source: {lead.get('source')}")

    # 2. Generate pitch (AI-powered if available)
    print("\n[2/4] Generating 3-line pitch...")
    pitch = generate_ai_pitch(lead, company, city) if use_ai else generate_pitch(lead, company, city)
    print(pitch)
    print()

    # 3. Log to sheet
    print("[3/4] Logging to Google Sheet...")
    log_result(row=2, company=company, city=city, lead=lead, pitch=pitch, status="done")

    # 4. Schedule outreach
    print("[4/4] Scheduling outreach + follow-up...")
    schedule_outreach(lead, company, city, pitch)

    print("\n" + "=" * 60)
    print("Pipeline complete. Record this output for your screen recording.")
    print("=" * 60)


def main() -> None:
    use_ai = True
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    if "--no-ai" in flags:
        use_ai = False

    if len(args) == 2:
        company, city = args[0], args[1]
    else:
        company, city = "Zomato", "Gurgaon"
        print("No args provided — running demo with Zomato / Gurgaon")
        print("Usage: python3 main.py <Company> <City> [--no-ai]\n")

    run_pipeline(company, city, use_ai=use_ai)


if __name__ == "__main__":
    main()
