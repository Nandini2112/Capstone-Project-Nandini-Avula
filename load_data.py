import sqlite3

from database import CountryDatabaseManager
from scraper import scrape_first_countries


def load_countries() -> int:
    manager = CountryDatabaseManager()
    manager.clear()
    loaded = 0

    for country in scrape_first_countries(limit=20):
        try:
            manager.create(country)
            loaded += 1
        except sqlite3.IntegrityError:
            existing = manager.get_by_name(country.name)
            if existing is None:
                raise

    print(f"Loaded {loaded} new country records.")
    print(f"Database now contains {len(manager.get_all())} country records.")
    return loaded


if __name__ == "__main__":
    load_countries()
