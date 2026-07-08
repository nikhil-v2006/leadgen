import argparse

from scripts.scraper import scrape_leads
from scripts.cleaner import clean_data
from scripts.exporter import export_excel
from scripts.google_sheets import export_google_sheets
from scripts.logger_config import logger


def run_project(export_excel_flag=True, export_google_flag=True):

    print("\nStarting Lead Generation Automation...\n")

    logger.info("Project started")

    df = scrape_leads()
    if df.empty:
        logger.warning("No leads collected; ending run.")
        print("No data collected")
        return False

    print(f"Collected {len(df)} leads")

    cleaned_df = clean_data(df)

    if export_excel_flag:
        export_excel(cleaned_df)

    if export_google_flag:
        export_google_sheets(cleaned_df)

    logger.info("Project completed successfully")

    print("\nAutomation Completed Successfully!")
    return True


def parse_args():
    parser = argparse.ArgumentParser(
        description="Lead Generation Automation"
    )
    parser.add_argument(
        "--no-google",
        action="store_true",
        help="Skip Google Sheets export"
    )
    parser.add_argument(
        "--no-excel",
        action="store_true",
        help="Skip Excel export"
    )
    parser.add_argument(
        "--only-google",
        action="store_true",
        help="Export only to Google Sheets"
    )
    parser.add_argument(
        "--only-excel",
        action="store_true",
        help="Export only to Excel"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    export_excel_flag = not args.no_excel
    export_google_flag = not args.no_google

    if args.only_excel:
        export_google_flag = False
        export_excel_flag = True
    elif args.only_google:
        export_excel_flag = False
        export_google_flag = True

    try:
        success = run_project(
            export_excel_flag=export_excel_flag,
            export_google_flag=export_google_flag
        )
        if not success:
            raise RuntimeError("Project did not produce output")
    except Exception as err:
        logger.exception("Project failed")
        print(f"Automation failed: {err}")
        raise


if __name__ == "__main__":
    main()