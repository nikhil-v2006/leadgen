from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
OUTPUT_FILE = DATA_DIR / "cleaned_leads.xlsx"
SOURCE_URL = "https://realpython.github.io/fake-jobs/"
MAX_LEADS = 30
GOOGLE_SHEET_TITLE = "Lead Generation Automation"
CREDENTIALS_FILES = [
    BASE_DIR / "credentials.json",
    BASE_DIR / "creadentials.json"
]
SCHEDULE_TIME = "10:00"
