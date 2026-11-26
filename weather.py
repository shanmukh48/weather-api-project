"""Fetch current weather from the wttr.in API and save it to a file.

wttr.in needs no API key, so this runs as-is:
    python weather.py            # weather for Simsbury, CT
    python weather.py --city new-york

Each run writes a timestamped JSON file into data/, e.g.
data/weather-2026-11-26T16-15-00.json
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

# A few cities to pick from (wttr.in takes a place name).
CITIES = {
    "simsbury": "Simsbury,CT",
    "new-york": "New York",
    "boston": "Boston",
    "san-francisco": "San Francisco",
}

API_URL = "https://wttr.in/{place}"


def fetch_weather(place: str) -> dict:
    """Call wttr.in and return the parsed JSON response."""
    response = requests.get(
        API_URL.format(place=place), params={"format": "j1"}, timeout=15
    )
    response.raise_for_status()
    return response.json()


def save_weather(city: str, data: dict, data_dir: Path) -> Path:
    """Save the API response as a timestamped JSON file. Returns its path."""
    data_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%S")
    path = data_dir / f"weather-{city}-{stamp}.json"
    payload = {"city": city, "fetched_at_utc": stamp, "api_response": data}
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch weather and save it to a file.")
    parser.add_argument(
        "--city",
        default="simsbury",
        choices=sorted(CITIES),
        help="City to fetch weather for (default: simsbury)",
    )
    parser.add_argument(
        "--data-dir",
        default=Path(__file__).parent / "data",
        type=Path,
        help="Folder to save JSON files into (default: ./data)",
    )
    args = parser.parse_args()

    try:
        data = fetch_weather(CITIES[args.city])
    except requests.RequestException as exc:
        print(f"Could not reach the weather API: {exc}", file=sys.stderr)
        return 1

    path = save_weather(args.city, data, args.data_dir)
    current = (data.get("current_condition") or [{}])[0]
    print(f"Saved {path}")
    print(
        f"{args.city.title()}: {current.get('temp_F')} F, "
        f"feels like {current.get('FeelsLikeF')} F, "
        f"humidity {current.get('humidity')}%, "
        f"{current.get('weatherDesc', [{}])[0].get('value', '')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
