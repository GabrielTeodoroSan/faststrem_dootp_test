from pydantic import BaseModel, NonNegativeFloat


class Product(BaseModel):
    title: str 
    price: NonNegativeFloat
    image: str
    

class User(BaseModel):
    name: str 
    card_number: int
    