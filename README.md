# Weather API Project

A small Python project that fetches current weather from the
[wttr.in API](https://github.com/chubin/wttr.in) and stores it as a JSON
file. No API key needed.

## How it works

`weather.py` calls the wttr.in API for a city, then saves the full API
response into `data/` as a timestamped JSON file, e.g.
`data/weather-simsbury-2026-11-26T16-15-00.json`. It also saves the
same current conditions as an Excel file with the same name, e.g.
`data/weather-simsbury-2026-11-26T16-15-00.xlsx`, with one sheet
("Weather") listing the temperature, feels-like, humidity, wind, and
the other main fields. The Excel file is written with the `openpyxl`
library.

## Setup

```bash
pip install -r requirements.txt
```

## Run it

```bash
python weather.py                  # Simsbury, CT (default)
python weather.py --city new-york  # other cities: boston, san-francisco
```

Each run prints the temperature and the path of the file it saved.

## Pushing to GitHub

```bash
git init
git add .
git commit -m "Fetch weather from Open-Meteo and save as JSON"
gh repo create weather-api-project --public --source=. --push
```

(`gh auth login` first, if you haven't signed in to GitHub on this machine.)
