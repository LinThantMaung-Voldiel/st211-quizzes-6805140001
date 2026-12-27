from unittest.mock import Mock


def test_side_effect_function():
    mock_service = Mock()

    mock_service.double.side_effect = lambda x: x * 2

    assert mock_service.double(5) == 10
    assert mock_service.double(10) == 20

    assert mock_service.double.call_count == 2
    