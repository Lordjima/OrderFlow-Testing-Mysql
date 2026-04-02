def get_stock_response(product_id: str) -> dict:
    """
    Simule la réponse renvoyée par un provider HTTP.
    Cette fonction sert de base aux exercices de testing de contrat.
    """
    return {
        "productId": product_id,
        "quantityAvailable": 100,
    }
