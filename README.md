# weather-cli

A small CLI tool that prints the current weather for a given city using the [Open-Meteo](https://open-meteo.com/) API. No API key required.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
python -m src.cli               # uses WEATHER_DEFAULT_CITY or "Chicago"
python -m src.cli "San Francisco"
```

### Extended format

Prints an extended, human-readable report: temperature in both °F and °C,
wind direction as a 16-point compass bearing, a one-line summary, and a
"feels-like" description.

```bash
python -m src.cli extended-format               # uses WEATHER_DEFAULT_CITY or "Chicago"
python -m src.cli extended-format Chicago
python -m src.cli extended-format "San Francisco"
```

Example output:

```
Extended weather for Chicago:
  Temperature: 69.3°F (20.7°C)
  Wind direction: WSW
  Summary: Chicago: 69°F, partly cloudy, wind WSW 17km/h
  Feels-like: Feels warmer than expected
```

Set a default city via environment variable:

```bash
export WEATHER_DEFAULT_CITY="New York"
python -m src.cli
```

## Tests

```bash
pytest
```
