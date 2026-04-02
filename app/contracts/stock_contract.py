import json
from pathlib import Path


CONTRACT_PATH = Path(__file__).with_name("stock_contract.json")


def load_stock_contract() -> dict:
    with open(CONTRACT_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_stock_response(response: dict) -> tuple[bool, list[str]]:
    contract = load_stock_contract()
    errors: list[str] = []

    for field in contract["required_fields"]:
        if field not in response:
            errors.append(f"Champ manquant: {field}")

    if "quantityAvailable" in response and not isinstance(response["quantityAvailable"], int):
        errors.append("quantityAvailable doit être un entier")

    return (len(errors) == 0, errors)
