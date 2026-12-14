# Country Data Pipeline

This project scrapes the first 20 countries from Scrape This Site, stores them in SQLite, exposes CRUD operations through FastAPI, and exports and plots the data.

## Setup

Run all commands from the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

PowerShell script activation may be disabled. The explicit `.venv` interpreter commands below do not require activation.

## Run

1. Scrape and verify the first 20 countries:

```powershell
.\.venv\Scripts\python.exe scraper.py
```

2. Load them into the SQLite database:

```powershell
.\.venv\Scripts\python.exe load_data.py
```

3. Start the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8001
```

Open `http://127.0.0.1:8001/docs` for Swagger UI.

4. With the API running, export and plot in a second terminal:

```powershell
.\.venv\Scripts\python.exe client.py
```

## Generated files

- `countries.db`: SQLite database
- `exported_countries.csv`: API data in CSV format
- `population_vs_area.png`: population-versus-area scatter plot
