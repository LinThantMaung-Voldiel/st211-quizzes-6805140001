import random


def get_temperature():
    return random.randint(20, 40)


def get_weather_report():
    temperature = get_temperature()
    return f"Temperature: {temperature}°C"