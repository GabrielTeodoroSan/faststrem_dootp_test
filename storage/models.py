from pydantic import BaseModel, NonNegativeFloat


class Product(BaseModel):
    title: str 
    price: NonNegativeFloat
    image: str