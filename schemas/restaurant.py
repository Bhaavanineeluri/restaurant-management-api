from pydantic import BaseModel, EmailStr
from datetime import time

class RestaurantCreate(BaseModel):
    name: str
    address: str
    phone: str
    email: str
    opening_time: time
    closing_time: time


class RestaurantResponse(RestaurantCreate):
    id: int

    class Config:
        from_attributes = True