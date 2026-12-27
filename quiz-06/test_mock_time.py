from unittest.mock import patch
import time


def test_mock_time():
    with patch("time.time", return_value=1000000):
        current_time = time.time()

    assert current_time == 1000000