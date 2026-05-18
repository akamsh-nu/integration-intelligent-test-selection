payments_db = []

def create_payment(amount: float, currency: str):
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    
    payment = {"id": len(payments_db) + 1, "amount": amount, "currency": currency, "status": "processed"}
    payments_db.append(payment)
    return payment

def get_payments():
    return payments_db

# Modified for testing smart runner
