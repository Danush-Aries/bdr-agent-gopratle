"""Lead research: find Founder / HR / Events contact for a company + city."""
from __future__ import annotations

from config import DEMO_MODE, SEARCH_API_KEY


def find_lead(company: str, city: str) -> dict:
    """Find a relevant lead (Founder/HR/Events) for the company in the given city.

    Returns: {"name", "role", "contact", "source"}
    In DEMO_MODE returns plausible sample data so the pipeline is demonstrable.
    """
    if DEMO_MODE or not SEARCH_API_KEY:
        print(f"[research] DEMO_MODE: researching {company} in {city} (no search key)")
        return {
            "name": "Rahul Verma",
            "role": "Head of Events & Partnerships",
            "contact": "rahul.verma@" + company.lower().replace(" ", "") + ".com",
            "source": "demo sample (replace with real search)",
        }

    # --- Real implementation placeholder ---
    # Use SEARCH_API_KEY (e.g. Serper.dev) to search:
    #   f"{company} founder {city}" / f"{company} HR head {city}" / f"{company} events lead"
    # Then scrape the result page with scrapling to extract name/role/contact.
    # Example scrapling usage:
    #   from scrapling.core import StealthyFetcher
    #   page = StealthyFetcher.fetch(url, headless=True)
    #   ...
    print(f"[research] Search API configured but real fetching not wired yet.")
    return {
        "name": "",
        "role": "",
        "contact": "",
        "source": "search API key present, fetching not implemented",
    }
