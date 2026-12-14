from dataclasses import dataclass
import html
import re
from typing import List

import requests
from bs4 import BeautifulSoup


TARGET_URL = "https://www.scrapethissite.com/pages/simple/"


@dataclass
class Country:
    name: str
    capital: str
    population: int
    area: float


def scrape_first_countries(limit: int = 20) -> List[Country]:
    if limit < 1:
        raise ValueError("limit must be at least 1")

    response = requests.get(TARGET_URL, timeout=20)
    response.raise_for_status()

    page_text = response.content.decode("utf-8")
    soup = BeautifulSoup(page_text, "lxml")
    countries = []
    names = re.findall(
        r'<h3 class="country-name">\s*<i[^>]*></i>\s*(.*?)\s*</h3>',
        page_text,
        re.DOTALL,
    )

    for index, card in enumerate(soup.select("div.country")[:limit]):
        name = html.unescape(names[index]).strip()
        capital = card.select_one("span.country-capital").get_text(strip=True)
        population_text = card.select_one("span.country-population").get_text(strip=True)
        area_text = card.select_one("span.country-area").get_text(strip=True)

        countries.append(
            Country(
                name=name,
                capital=capital,
                population=int(population_text.replace(",", "").strip()),
                area=float(area_text.strip()),
            )
        )

    return countries


if __name__ == "__main__":
    for country in scrape_first_countries():
        print(country)
