import pytest
from unittest.mock import Mock


def test_mock_raises_exception():
    mock_service = Mock()

    mock_service.connect.side_effect = ConnectionError("Network unavailable")

    with pytest.raises(ConnectionError, match="Network unavailable"):
        mock_service.connect()

    mock_service.connect.assert_called_once()