from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: float
    rating: float
    platform: str