import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"


def city_to_coords(city: str) -> tuple[float, float]:
    response = requests.get(
        GEOCODE_URL,
        params={"name": city, "count": 1, "format": "json"},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()
    results = data.get("results")
    if not results:
        raise ValueError(f"No geocoding results for city: {city!r}")
    first = results[0]
    return float(first["latitude"]), float(first["longitude"])
