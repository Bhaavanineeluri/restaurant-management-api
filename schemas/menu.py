from pydantic import BaseModel

class MenuCreate(BaseModel):
    name: str
    category: str
    price: float
    description: str
    restaurant_id: int


class MenuResponse(MenuCreate):
    id: int

    class Config:
        from_attributes = True