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

Set a default city via environment variable:

```bash
export WEATHER_DEFAULT_CITY="New York"
python -m src.cli
```

## Tests

```bash
pytest
```
