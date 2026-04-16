import argparse
import sys

from src.config import default_city
from src.geocode import city_to_coords
from src.weather import get_weather


def format_weather(city: str, data: dict) -> str:
    current = data.get("current", {})
    units = data.get("current_units", {})
    temp = current.get("temperature_2m")
    wind = current.get("wind_speed_10m")
    humidity = current.get("relative_humidity_2m")
    return (
        f"Weather for {city}:\n"
        f"  Temperature: {temp}{units.get('temperature_2m', '')}\n"
        f"  Wind: {wind}{units.get('wind_speed_10m', '')}\n"
        f"  Humidity: {humidity}{units.get('relative_humidity_2m', '')}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print current weather for a city.")
    parser.add_argument("city", nargs="?", default=None, help="City name (optional)")
    args = parser.parse_args(argv)

    city = args.city or default_city()
    try:
        lat, lon = city_to_coords(city)
        data = get_weather(lat, lon)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(format_weather(city, data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
