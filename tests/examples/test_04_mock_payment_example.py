from unittest.mock import MagicMock
from app.domain.orders import checkout


def test_checkout_calls_payment_service_and_returns_payment_id():
    payment_service = MagicMock()
    payment_service.pay.return_value = "PAY-999"

    result = checkout(149.99, payment_service)

    payment_service.pay.assert_called_once_with(149.99)
    assert result == "PAY-999"
