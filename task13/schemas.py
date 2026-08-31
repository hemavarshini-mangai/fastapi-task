from pydantic import BaseModel

class ItemCreate(BaseModel):
    name: str
    category: str
    price: float

class ItemResponse(ItemCreate):
    id: int

    class Config:
        from_attributes = True