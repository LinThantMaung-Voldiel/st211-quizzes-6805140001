import random


def get_weather():
    conditions = ["sunny", "rainy", "cloudy"]
    return random.choice(conditions)
