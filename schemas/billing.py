from pydantic import BaseModel

class BillCreate(BaseModel):
    order_id: int
    tax: float
    discount: float


class PaymentUpdate(BaseModel):
    payment_status: str