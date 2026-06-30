from pydantic import BaseModel

class OrderCreate(BaseModel):
    customer_name: str
    table_id: int
    menu_id: int
    quantity: int


class OrderResponse(BaseModel):
    id: int
    customer_name: str
    table_id: int
    menu_id: int
    quantity: int
    total_amount: float
    status: str

    class Config:
        from_attributes = True