import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather(lat: float, lon: float) -> dict:
    response = requests.get(
        FORECAST_URL,
        params={
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,wind_speed_10m,wind_direction_10m,relative_humidity_2m,weather_code,apparent_temperature",
        },
        timeout=10,
    )
    response.raise_for_status()
    return response.json()
