class PaymentService:
    def pay(self, total: float) -> str:
        if total <= 0:
            raise ValueError("Le total doit être positif")
        return "PAY-001"
