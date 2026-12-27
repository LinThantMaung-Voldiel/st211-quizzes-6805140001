import json
from pathlib import Path

from mathutils import is_even


# Load test data from JSON file
data_file = Path(__file__).parent / "test_cases.json"

with open(data_file, "r") as file:
    test_cases = json.load(file)


def test_even_numbers_from_json():
    for case in test_cases:
        result = is_even(case["number"])
        assert result == case["expected"]