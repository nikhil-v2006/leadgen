from scripts.logger_config import logger
from config import DATA_DIR, OUTPUT_FILE


def export_excel(df):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_excel(OUTPUT_FILE, index=False)

    logger.info(f"Excel exported to {OUTPUT_FILE}")
    print(f"Excel file saved: {OUTPUT_FILE}")