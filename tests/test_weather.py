from unittest.mock import MagicMock, patch

from src.weather import get_weather


@patch("src.weather.requests.get")
def test_get_weather_returns_parsed_json(mock_get: MagicMock) -> None:
    payload = {
        "current": {
            "temperature_2m": 15.3,
            "wind_speed_10m": 8.1,
            "relative_humidity_2m": 64,
            "weather_code": 2,
        },
        "current_units": {
            "temperature_2m": "°C",
            "wind_speed_10m": "km/h",
            "relative_humidity_2m": "%",
        },
    }
    mock_response = MagicMock()
    mock_response.json.return_value = payload
    mock_response.raise_for_status = MagicMock()
    mock_get.return_value = mock_response

    result = get_weather(41.85, -87.65)

    assert result == payload
