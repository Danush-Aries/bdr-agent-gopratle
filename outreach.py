"""Draft and schedule outreach message + follow-up (sandbox/test only)."""
from __future__ import annotations

from config import DEMO_MODE, EMAIL_API_KEY, TELEGRAM_BOT_TOKEN


def schedule_outreach(lead: dict, company: str, city: str, pitch: str) -> dict:
    """Draft outreach and log the scheduled follow-up.

    In DEMO_MODE just prints the draft; no real messages are sent.
    """
    contact = lead.get("contact", "")
    subject = f"Events support for {company} ({city})"

    draft = {
        "to": contact,
        "subject": subject,
        "body": pitch,
        "follow_up": "3 days later: gentle bump with a one-line value add.",
        "status": "scheduled (demo)",
    }

    if DEMO_MODE or not EMAIL_API_KEY:
        print("[outreach] DEMO_MODE: outreach draft (no real send):")
        print(f"  To: {contact}")
        print(f"  Subject: {subject}")
        print(f"  Body:\n{pitch}\n")
        print(f"  Follow-up: {draft['follow_up']}")
        return draft

    # --- Real implementation placeholder ---
    # Use EMAIL_API_KEY (Resend/SendGrid/etc.) to send the email,
    # then schedule the follow-up 3 days later.
    print("[outreach] Email API configured but real sending not wired yet.")
    return draft
