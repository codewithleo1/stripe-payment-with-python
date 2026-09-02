import stripe
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

stripe.api_key = "your_secret_key_here"


class PaymentRequest(BaseModel):
    amount: int


class PaymentProcessRequest(BaseModel):
    token: str
    amount: int


@app.post("/create-payment-intent")
async def create_payment_intent(payment_request: PaymentRequest):
    try:
        intent = stripe.PaymentIntent.create(
            amount=payment_request.amount,
            currency="usd",
            payment_method_types=["card"],  # deprecated by Stripe
        )
        return {
            "message": "Payment intent created successfully",
            "payment_intent_id": intent.id,
            "amount": intent.amount,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/process-payment")
async def process_payment(payment_process_request: PaymentProcessRequest):
    try:
        intent = stripe.PaymentIntent.confirm(
            payment_process_request.token,
        )
        return {"message": "Payment processed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
