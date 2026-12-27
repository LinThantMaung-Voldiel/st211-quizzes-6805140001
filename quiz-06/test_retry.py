from unittest.mock import Mock
from retry import charge_with_retry


def test_charge_succeeds_after_retries():
    mock_gateway = Mock()

    mock_gateway.charge.side_effect = [
        ConnectionError("Network error"),
        ConnectionError("Network error"),
        "SUCCESS",
    ]

    result = charge_with_retry(mock_gateway, 100)

    assert result == "SUCCESS"
    assert mock_gateway.charge.call_count == 3
    mock_gateway.charge.assert_called_with(100)

import pytest


def test_charge_fails_after_all_retries():
    mock_gateway = Mock()

    mock_gateway.charge.side_effect = [
        ConnectionError("Network error"),
        ConnectionError("Network error"),
        ConnectionError("Network error"),
    ]

    with pytest.raises(ConnectionError, match="Network error"):
        charge_with_retry(mock_gateway, 100)

    assert mock_gateway.charge.call_count == 3