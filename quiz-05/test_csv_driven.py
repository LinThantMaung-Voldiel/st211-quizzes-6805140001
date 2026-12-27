import csv
from pathlib import Path

from validate import validate_login


# Load test data from CSV file
data_file = Path(__file__).parent / "logins.csv"

with open(data_file, "r", newline="") as file:
    reader = csv.DictReader(file)
    test_cases = list(reader)


def test_login_from_csv():
    for case in test_cases:
        username = case["username"]
        password = case["password"]
        expected = case["expected"].lower() == "true"

        result = validate_login(username, password)

        assert result == expected