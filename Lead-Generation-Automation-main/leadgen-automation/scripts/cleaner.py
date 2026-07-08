from scripts.logger_config import logger


def clean_data(df):
    logger.info("Cleaning data")

    df = df.copy()
    df.drop_duplicates(inplace=True)
    df.fillna("Not Available", inplace=True)
    df = df.apply(lambda col: col.map(lambda x: x.strip() if isinstance(x, str) else x))

    logger.info("Data cleaning completed")

    return df