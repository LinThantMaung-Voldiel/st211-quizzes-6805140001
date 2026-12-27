from unittest.mock import Mock
from payment import OrderProcessor


def test_process_order():
    mock_gateway = Mock()
    mock_gateway.charge.return_value = "SUCCESS"

    processor = OrderProcessor(mock_gateway)

    result = processor.process_order(100)

    assert result == "SUCCESS"
    mock_gateway.charge.assert_called_once_with(100)
def test_invalid_order_does_not_charge():
    mock_gateway = Mock()
    processor = OrderProcessor(mock_gateway)

    try:
        processor.process_order(-50)
        assert False, "Expected ValueError"
    except ValueError as error:
        assert str(error) == "Amount must be positive"

    mock_gateway.charge.assert_not_called()