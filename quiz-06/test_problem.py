from weather import get_weather


def test_get_weather():
    result = get_weather()

    assert result in ["sunny", "rainy", "cloudy"]