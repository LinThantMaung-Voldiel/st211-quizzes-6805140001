from unittest.mock import patch
from weather_service import get_weather_report


def test_weather_report_with_patched_temperature():
    with patch("weather_service.get_temperature", return_value=25):
        result = get_weather_report()

    assert result == "Temperature: 25°C"