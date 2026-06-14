from fastapi import APIRouter
from pydantic import BaseModel
from app.services import payment_service

router = APIRouter()

class PaymentCreate(BaseModel):
    amount: float
    currency: str = "USD"

@router.post("/")
def create_payment(payment: PaymentCreate):
    # Simulate logging payment initiation
    print(f"Initiating payment of {payment.amount} {payment.currency}")
    return payment_service.create_payment(payment.amount, payment.currency)

@router.get("/")
def get_payments():
    return payment_service.get_payments()
