"""Template 3-line pitch generator (fallback for ai_pitch.py)."""
from __future__ import annotations

from config import GOPRATLE_PITCH, YOUR_NAME


def generate_pitch(lead: dict, company: str, city: str) -> str:
    """Return a 3-line outreach pitch for the lead."""
    name = lead.get("name", "there")
    role = lead.get("role", "the events lead")

    lines = [
        f"Hi {name}, I saw you lead events at {company} in {city}.",
        (
            "We run GoPratle—a marketplace that connects event hosts with vetted "
            "planners, DJs, and crew so hosts skip the guesswork and planners "
            "get visibility without client-hunting."
        ),
        f"Worth a quick chat to see if GoPratle could help {company} run smoother events? — {YOUR_NAME}",
    ]
    return "\n".join(lines)
