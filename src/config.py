import os


def default_city() -> str:
    return os.environ.get("WEATHER_DEFAULT_CITY", "Chicago")
