from unittest.mock import patch
from weather_service import get_weather_report


@patch("weather_service.get_temperature", return_value=30)
def test_weather_report(mock_temperature):
    result = get_weather_report()

    assert result == "Temperature: 30°C"
    mock_temperature.assert_called_once()