from pydantic import BaseModel

class TableCreate(BaseModel):
    table_number: int
    capacity: int
    restaurant_id: int


class TableResponse(TableCreate):
    id: int
    status: str

    class Config:
        from_attributes = True