from unittest.mock import Mock


def test_mock_return_value():
    fake_weather = Mock()

    fake_weather.return_value = "sunny"

    result = fake_weather()

    assert result == "sunny"
    fake_weather.assert_called_once()
class WeatherService:
    def get_temperature(self):
        return 25


def test_mock_with_spec():
    service = Mock(spec=WeatherService)

    service.get_temperature.return_value = 30

    assert service.get_temperature() == 30