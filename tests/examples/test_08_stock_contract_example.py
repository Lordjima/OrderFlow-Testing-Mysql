from app.contracts.stock_contract import validate_stock_response
from app.services.inventory_provider import get_stock_response


def test_stock_response_respects_contract():
    response = get_stock_response("P1")

    is_valid, errors = validate_stock_response(response)

    assert is_valid is True
    assert errors == []


def test_stock_response_fails_if_required_field_is_missing():
    bad_response = {"productId": "P1"}

    is_valid, errors = validate_stock_response(bad_response)

    assert is_valid is False
    assert "Champ manquant: quantityAvailable" in errors
