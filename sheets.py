"""Google Sheets integration: read pending leads and log results."""
from __future__ import annotations

from config import DEMO_MODE, GOOGLE_SHEET_ID, GOOGLE_SHEETS_CREDENTIALS_PATH


def read_pending_leads(sheet_id: str | None = None) -> list[dict]:
    """Return leads waiting to be processed.

    Each lead: {"row": int, "company": str, "city": str}.
    In DEMO_MODE returns a sample lead so you can record a run without keys.
    """
    sheet_id = sheet_id or GOOGLE_SHEET_ID

    if DEMO_MODE or not sheet_id:
        print("[sheets] DEMO_MODE: using sample lead (no Google Sheet connected)")
        return [
            {"row": 2, "company": "Zomato", "city": "Gurgaon"},
            {"row": 3, "company": "Swiggy", "city": "Bengaluru"},
        ]

    try:
        import gspread
        from google.oauth2.service_account import Credentials

        scopes = ["https://www.googleapis.com/auth/spreadsheets"]
        creds = Credentials.from_service_account_file(
            GOOGLE_SHEETS_CREDENTIALS_PATH, scopes=scopes
        )
        client = gspread.authorize(creds)
        sheet = client.open_by_key(sheet_id).sheet1
        records = sheet.get_all_records()

        leads = []
        for idx, rec in enumerate(records, start=2):
            company = str(rec.get("Company", "")).strip()
            city = str(rec.get("City", "")).strip()
            status = str(rec.get("Status", "")).strip().lower()
            if company and city and status != "done":
                leads.append({"row": idx, "company": company, "city": city})
        return leads
    except Exception as exc:  # noqa: BLE001
        print(f"[sheets] Could not read sheet: {exc}")
        return []


def log_result(row: int, company: str, city: str, lead: dict, pitch: str, status: str = "done") -> None:
    """Write research + pitch back to the sheet."""
    if DEMO_MODE or not GOOGLE_SHEET_ID:
        print(
            f"[sheets] DEMO_MODE: would log row {row} | {company} | {city} | "
            f"lead={lead.get('name')} | status={status}"
        )
        print(f"[sheets] Pitch: {pitch}")
        return

    try:
        import gspread
        from google.oauth2.service_account import Credentials

        scopes = ["https://www.googleapis.com/auth/spreadsheets"]
        creds = Credentials.from_service_account_file(
            GOOGLE_SHEETS_CREDENTIALS_PATH, scopes=scopes
        )
        client = gspread.authorize(creds)
        sheet = client.open_by_key(GOOGLE_SHEET_ID).sheet1

        # Assumes columns: Company | City | Lead Name | Lead Role | Contact | Pitch | Status
        sheet.update(f"C{row}:G{row}", [[
            lead.get("name", ""),
            lead.get("role", ""),
            lead.get("contact", ""),
            pitch,
            status,
        ]])
        print(f"[sheets] Logged result for row {row} ({company})")
    except Exception as exc:  # noqa: BLE001
        print(f"[sheets] Could not log result: {exc}")
