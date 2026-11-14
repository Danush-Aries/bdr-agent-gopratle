"""AI-powered pitch generator — the 'something new' that makes the agent stand out.

Uses an OpenAI-compatible LLM to write a unique, personalized 3-line pitch per
lead based on their actual role and company. Falls back to a solid template if
no API key is configured (demo mode).
"""
from __future__ import annotations

import os

import requests

from config import GOPRATLE_PITCH, YOUR_NAME

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_ai_pitch(lead: dict, company: str, city: str) -> str:
    """Generate a personalized 3-line pitch using an LLM.

    Falls back to the template pitch if OPENROUTER_API_KEY is not set.
    """
    api_key = os.getenv("OPENROUTER_API_KEY", "")
    if not api_key:
        return generate_template_pitch(lead, company, city)

    name = lead.get("name", "there")
    role = lead.get("role", "the events lead")

    system_prompt = (
        "You write short, cold-outreach pitches (exactly 3 lines) for GoPratle, "
        "a marketplace that connects event hosts with vetted planners, DJs, and "
        "crew. Keep each line under 20 words. Tone: friendly, specific, not "
        "salesy. Reference the lead's role and city naturally."
    )
    user_prompt = (
        f"Lead: {name}, {role} at {company} in {city}. "
        f"GoPratle value prop: {GOPRATLE_PITCH} "
        "Write exactly 3 lines: (1) hook referencing their role/city, "
        "(2) one-sentence GoPratle value, (3) soft CTA. Sign with "
        f"{YOUR_NAME}."
    )

    try:
        resp = requests.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "openrouter/auto",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.7,
                "max_tokens": 200,
            },
            timeout=30,
        )
        resp.raise_for_status()
        content = resp.json()["choices"][0]["message"]["content"].strip()
        return content
    except Exception as exc:  # noqa: BLE001
        print(f"[ai_pitch] LLM call failed ({exc}); falling back to template.")
        return generate_template_pitch(lead, company, city)


def generate_template_pitch(lead: dict, company: str, city: str) -> str:
    """Fallback template 3-line pitch."""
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
