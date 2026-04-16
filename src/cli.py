import argparse
import sys

from src.config import default_city
from src.formatter import (
    feels_like_description,
    format_summary,
    format_temperature,
    wind_direction,
)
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


def format_extended(city: str, data: dict) -> str:
    current = data.get("current", {}) or {}
    temp_c = current.get("temperature_2m")
    feels_c = current.get("apparent_temperature")
    wind_deg = current.get("wind_direction_10m")

    # format_summary reads the city from the dict — pass it in.
    enriched = dict(data)
    enriched["city"] = city

    lines = [f"Extended weather for {city}:"]

    if temp_c is not None:
        lines.append(
            f"  Temperature: {format_temperature(temp_c, 'F')} "
            f"({format_temperature(temp_c, 'C')})"
        )
    else:
        lines.append("  Temperature: n/a")

    if wind_deg is not None:
        lines.append(f"  Wind direction: {wind_direction(float(wind_deg))}")
    else:
        lines.append("  Wind direction: n/a")

    lines.append(f"  Summary: {format_summary(enriched)}")

    if temp_c is not None and feels_c is not None:
        temp_f = temp_c * 9 / 5 + 32
        feels_f = feels_c * 9 / 5 + 32
        lines.append(f"  Feels-like: {feels_like_description(temp_f, feels_f)}")
    else:
        lines.append("  Feels-like: n/a")

    return "\n".join(lines)


def _fetch(city: str) -> dict:
    lat, lon = city_to_coords(city)
    return get_weather(lat, lon)


def main(argv: list[str] | None = None) -> int:
    raw = sys.argv[1:] if argv is None else list(argv)

    command = None
    if raw and raw[0] == "extended-format":
        command = "extended-format"
        raw = raw[1:]

    parser = argparse.ArgumentParser(
        description="Print current weather for a city.",
        usage="%(prog)s [extended-format] [city]",
    )
    parser.add_argument("city", nargs="?", default=None, help="City name (optional)")
    args = parser.parse_args(raw)

    city = args.city or default_city()
    try:
        data = _fetch(city)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if command == "extended-format":
        print(format_extended(city, data))
    else:
        print(format_weather(city, data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
