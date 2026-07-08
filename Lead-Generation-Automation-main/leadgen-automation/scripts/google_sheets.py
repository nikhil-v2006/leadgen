import gspread
from oauth2client.service_account import ServiceAccountCredentials
from scripts.logger_config import logger
from config import CREDENTIALS_FILES, GOOGLE_SHEET_TITLE


def find_credentials_file():
    for candidate in CREDENTIALS_FILES:
        if candidate.exists():
            return candidate
    return None


def export_google_sheets(df):

    credentials_path = find_credentials_file()
    if credentials_path is None:
        logger.error(
            f"No credentials file found. Checked: {[str(path) for path in CREDENTIALS_FILES]}"
        )
        print("Google Sheets export skipped: credentials.json not found.")
        return

    try:
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = ServiceAccountCredentials.from_json_keyfile_name(
            str(credentials_path),
            scope
        )

        client = gspread.authorize(creds)
        sheet = client.create(GOOGLE_SHEET_TITLE)
        worksheet = sheet.get_worksheet(0)
        worksheet.update([df.columns.values.tolist()] + df.values.tolist())

        logger.info("Google Sheet created successfully")
        print("\nGoogle Sheet Created Successfully!")
        print(f"Sheet URL: {sheet.url}")
    except Exception as exc:
        logger.exception("Google Sheets Export Error")
        print(f"Google Sheets export failed: {exc}")