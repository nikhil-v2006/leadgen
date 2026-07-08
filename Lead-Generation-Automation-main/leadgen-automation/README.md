# LeadGen Automation

This project automates lead collection, cleaning, export, and Google Sheets upload.

## What it does
- Scrapes sample company lead data
- Cleans and normalizes records
- Removes duplicates
- Exports data to Excel
- Uploads data to Google Sheets
- Logs execution to `logs/automation.log`

## Setup
1. Create a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your Google service account credentials file to the project root.
   - Name it `credentials.json`
   - `creadentials.json` is also accepted for backwards compatibility

## Run
Run the full pipeline:

```bash
python main.py
```

Export only Excel:

```bash
python main.py --only-excel
```

Export only Google Sheets:

```bash
python main.py --only-google
```

Skip Google Sheets export:

```bash
python main.py --no-google
```

## Scheduler
Run the scheduler from the project root:

```bash
python -m scripts.scheduler
```

## Notes
- `data/` and `logs/` are generated automatically.
- `credentials.json` is excluded from version control.
