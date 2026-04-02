def checkout(total: float, payment_service):
    payment_id = payment_service.pay(total)
    return payment_id
