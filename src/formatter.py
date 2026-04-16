from __future__ import annotations

WEATHER_CODE_DESCRIPTIONS = {
    0: "clear sky",
    1: "mainly clear",
    2: "partly cloudy",
    3: "overcast",
    45: "fog",
    48: "depositing rime fog",
    51: "light drizzle",
    53: "moderate drizzle",
    55: "dense drizzle",
    56: "light freezing drizzle",
    57: "dense freezing drizzle",
    61: "light rain",
    63: "moderate rain",
    65: "heavy rain",
    66: "light freezing rain",
    67: "heavy freezing rain",
    71: "light snow",
    73: "moderate snow",
    75: "heavy snow",
    77: "snow grains",
    80: "light rain showers",
    81: "moderate rain showers",
    82: "violent rain showers",
    85: "light snow showers",
    86: "heavy snow showers",
    95: "thunderstorm",
    96: "thunderstorm with light hail",
    99: "thunderstorm with heavy hail",
}

_COMPASS_16 = [
    "N", "NNE", "NE", "ENE",
    "E", "ESE", "SE", "SSE",
    "S", "SSW", "SW", "WSW",
    "W", "WNW", "NW", "NNW",
]


def format_temperature(value: float, unit: str) -> str:
    unit_norm = unit.strip().upper().lstrip("°")
    if unit_norm not in ("F", "C"):
        raise ValueError(f"Unsupported temperature unit: {unit!r}")

    # Open-Meteo returns Celsius by default. Treat inputs >= 200 as Kelvin
    # (a reasonable heuristic: real-world Celsius temps never reach 200).
    celsius = value - 273.15 if value >= 200 else value

    if unit_norm == "C":
        converted = celsius
    else:
        converted = celsius * 9 / 5 + 32

    return f"{round(converted, 1)}°{unit_norm}"


def wind_direction(degrees: float) -> str:
    normalized = degrees % 360
    index = int((normalized + 11.25) // 22.5) % 16
    return _COMPASS_16[index]


def format_summary(weather_data: dict) -> str:
    current = weather_data.get("current", {}) or {}
    units = weather_data.get("current_units", {}) or {}

    city = (
        weather_data.get("city")
        or weather_data.get("location")
        or weather_data.get("name")
        or "Unknown"
    )

    temp_c = current.get("temperature_2m")
    code = current.get("weather_code")
    wind_speed = current.get("wind_speed_10m")
    wind_deg = current.get("wind_direction_10m")

    if temp_c is None:
        temp_str = "n/a"
    else:
        temp_f = round(temp_c * 9 / 5 + 32)
        temp_str = f"{temp_f}°F"

    condition = WEATHER_CODE_DESCRIPTIONS.get(code, "unknown conditions")

    if wind_deg is None or wind_speed is None:
        wind_str = "wind n/a"
    else:
        compass = wind_direction(float(wind_deg))
        wind_unit = units.get("wind_speed_10m", "km/h")
        wind_str = f"wind {compass} {round(float(wind_speed))}{wind_unit}"

    return f"{city}: {temp_str}, {condition}, {wind_str}"


def feels_like_description(temp_f: float, feels_like_f: float) -> str:
    diff = feels_like_f - temp_f
    if abs(diff) < 2:
        return "Feels about right"
    if diff > 0:
        return "Feels warmer than expected"
    return "Feels colder than expected"
