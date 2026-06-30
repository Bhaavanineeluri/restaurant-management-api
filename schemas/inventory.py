from pydantic import BaseModel

class InventoryCreate(BaseModel):
    ingredient_name: str
    quantity: int
    unit: str
    low_stock_limit: int