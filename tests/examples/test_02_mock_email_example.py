from unittest.mock import MagicMock
from app.domain.users import create_user


def test_create_user_calls_email_service_once_with_expected_email():
    email_service = MagicMock()
    user = {"email": "alice@example.com", "first_name": "Alice", "last_name": "Martin"}

    result = create_user(user, email_service)

    email_service.assert_called_once_with("alice@example.com", "Bienvenue")
    assert result == user
