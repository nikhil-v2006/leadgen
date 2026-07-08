import requests
from bs4 import BeautifulSoup
import pandas as pd
from requests.exceptions import RequestException
from scripts.logger_config import logger
from config import SOURCE_URL, MAX_LEADS


def generate_email(company_name):
    company = company_name.lower().replace(" ", "")
    return f"contact@{company}.com"


def scrape_leads(url=SOURCE_URL, max_leads=MAX_LEADS):

    logger.info("Starting data scraping")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except RequestException as exc:
        logger.error(f"Failed to fetch website data: {exc}")
        return pd.DataFrame()

    soup = BeautifulSoup(response.text, "lxml")

    jobs = soup.find_all("div", class_="card-content")

    leads = []

    for job in jobs[:max_leads]:

        try:
            company = job.find("h3", class_="company").text.strip()

            location = job.find(
                "p",
                class_="location"
            ).text.strip()

            website = url

            email = generate_email(company)

            leads.append({
                "Name": company,
                "Email": email,
                "Website": website,
                "Location": location
            })

        except Exception as exc:
            logger.warning(f"Skipping entry due to error: {exc}")

    logger.info(f"Collected {len(leads)} leads")

    return pd.DataFrame(leads)