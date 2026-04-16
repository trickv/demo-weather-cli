from unittest.mock import MagicMock, patch

from src.geocode import city_to_coords


@patch("src.geocode.requests.get")
def test_city_to_coords_returns_lat_lon(mock_get: MagicMock) -> None:
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "results": [{"latitude": 41.85, "longitude": -87.65, "name": "Chicago"}]
    }
    mock_response.raise_for_status = MagicMock()
    mock_get.return_value = mock_response

    lat, lon = city_to_coords("Chicago")

    assert lat == 41.85
    assert lon == -87.65
