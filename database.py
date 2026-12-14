import sqlite3
from pathlib import Path
from typing import Dict, List, Optional

from scraper import Country


class CountryDatabaseManager:
    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path or Path(__file__).resolve().parent / "countries.db"
        self._create_table()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _create_table(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS countries (
                    name TEXT PRIMARY KEY,
                    capital TEXT NOT NULL,
                    population INTEGER NOT NULL,
                    area REAL NOT NULL
                )
                """
            )

    def create(self, country: Country) -> Country:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO countries (name, capital, population, area)
                VALUES (?, ?, ?, ?)
                """,
                (country.name, country.capital, country.population, country.area),
            )
        return country

    def get_all(self) -> List[Dict]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT name, capital, population, area FROM countries ORDER BY name"
            ).fetchall()
        return [dict(row) for row in rows]

    def get_by_name(self, name: str) -> Optional[Dict]:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT name, capital, population, area FROM countries WHERE name = ?",
                (name,),
            ).fetchone()
        return dict(row) if row else None

    def update(self, name: str, capital: str, population: int, area: float) -> Optional[Dict]:
        with self._connect() as connection:
            cursor = connection.execute(
                """
                UPDATE countries
                SET capital = ?, population = ?, area = ?
                WHERE name = ?
                """,
                (capital, population, area, name),
            )
            if cursor.rowcount == 0:
                return None
        return self.get_by_name(name)

    def delete(self, name: str) -> bool:
        with self._connect() as connection:
            cursor = connection.execute(
                "DELETE FROM countries WHERE name = ?",
                (name,),
            )
        return cursor.rowcount > 0

    def clear(self) -> None:
        with self._connect() as connection:
            connection.execute("DELETE FROM countries")
