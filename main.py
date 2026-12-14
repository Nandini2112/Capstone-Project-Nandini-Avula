import sqlite3

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from database import CountryDatabaseManager
from scraper import Country


app = FastAPI(title="Country Data API")
manager = CountryDatabaseManager()


class CountryCreate(BaseModel):
    name: str
    capital: str
    population: int
    area: float


class CountryUpdate(BaseModel):
    capital: str
    population: int
    area: float


@app.get("/countries")
def get_countries():
    return manager.get_all()


@app.get("/countries/{country_name}")
def get_country(country_name: str):
    country = manager.get_by_name(country_name)
    if country is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return country


@app.post("/countries", status_code=status.HTTP_201_CREATED)
def create_country(country: CountryCreate):
    try:
        return manager.create(
            Country(
                name=country.name,
                capital=country.capital,
                population=country.population,
                area=country.area,
            )
        )
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Country already exists")


@app.put("/countries/{country_name}")
def update_country(country_name: str, country: CountryUpdate):
    updated = manager.update(
        country_name,
        country.capital,
        country.population,
        country.area,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return updated


@app.delete("/countries/{country_name}")
def delete_country(country_name: str):
    if not manager.delete(country_name):
        raise HTTPException(status_code=404, detail="Country not found")
    return {"deleted": country_name}
