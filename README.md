# BDR Lead Enrichment & Outreach Agent — GoPratle

Starter agent for the GoPratle AI Workflow & Automation Intern assignment.

## What it does
1. **Trigger**: Accepts a Company Name + City (CLI arg, Google Sheet row, or demo sample).
2. **Research**: Finds the Founder / HR / Events lead for that company + city.
3. **Enrich**: Pulls their profile/contact info.
4. **Pitch**: Writes a tailored 3-line pitch for GoPratle — **AI-powered** (OpenRouter/LLM) with template fallback.
5. **Log**: Writes the result back to a Google Sheet (or prints in demo mode).
6. **Outreach**: Drafts/schedules an outreach message + follow-up (sandbox/test only).

## Files
| File | Purpose |
|------|---------|
| `config.py` | Settings, API keys, GoPratle value prop |
| `sheets.py` | Google Sheet read/write (demo mode included) |
| `research.py` | Web lead research (scrapling + demo fallback) |
| `pitch.py` | Template 3-line pitch generator |
| `ai_pitch.py` | **AI-powered** personalized pitch (OpenRouter LLM) |
| `outreach.py` | Outreach draft + scheduler |
| `main.py` | Orchestrates the full pipeline |
| `requirements.txt` | Python dependencies |
| `.env.example` | Copy to `.env` and fill in your keys |

## Quick start (demo mode — no API keys needed)

```bash
cd /home/lust/bdr-agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run demo with a sample company (AI pitch falls back to template)
python3 main.py "Zomato" "Gurgaon"
```

You'll see the full pipeline output in the terminal — record your screen here to show it running end-to-end.

## Plug in real credentials (for live runs)

1. Copy `.env.example` to `.env` and fill in your own keys **locally**:
   - `GOOGLE_SHEET_ID` — your Google Sheet ID
   - `GOOGLE_SHEETS_CREDENTIALS_PATH` — path to service-account JSON
   - `SEARCH_API_KEY` — Serper.dev or Google Custom Search key (for live lead research)
   - `NVIDIA_API_KEY` — your NVIDIA NIM API key (for AI-powered pitches — the "something new")
   - `EMAIL_API_KEY` — your email provider key (Resend/SendGrid/etc.)
   - `TELEGRAM_BOT_TOKEN` — if you want Telegram trigger

⚠️ **Never commit `.env` with real keys to GitHub.** It's already in `.gitignore`.

The NVIDIA NIM key is used **locally only** (tested with a real key but never committed to this repo).

2. Set `DEMO_MODE=false` in `.env`
3. Run: `python3 main.py "Company Name" "City"`

## Screen-recording tips for GoPratle
- Run `python3 main.py "Zomato" "Gurgaon"` in demo mode first to capture a clean end-to-end run.
- Show: terminal input → research output → AI-generated 3-line pitch → sheet log → outreach draft.
- Then save your workflow JSON / agent config or push the script to GitHub and share the link (as GoPratle requested).
