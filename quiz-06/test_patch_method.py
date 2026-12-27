from unittest.mock import patch
from payment import PaymentGateway, OrderProcessor


def test_patch_gateway_method():
    gateway = PaymentGateway()

    with patch.object(gateway, "charge", return_value="MOCKED SUCCESS") as mock_charge:
        processor = OrderProcessor(gateway)
        result = processor.process_order(200)

    assert result == "MOCKED SUCCESS"
    mock_charge.assert_called_once_with(200)