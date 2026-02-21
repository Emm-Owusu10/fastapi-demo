from pydantic import BaseModel

# class to represent a product in the inventory
class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int


