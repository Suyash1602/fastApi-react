
from pydantic import BaseModel

# Pydantic model for product data validation and serialization
class Product(BaseModel):
    """
    Product schema for request and response validation.
    Attributes:
        id (int): Unique identifier for the product.
        name (str): Name of the product.
        description (str): Description of the product.
        price (float): Price of the product.
        quantity (int): Available quantity in stock.
    """
    id: int
    name: str
    description: str
    price: float
    quantity: int

