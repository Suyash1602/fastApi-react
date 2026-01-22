from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float

# Base class for all SQLAlchemy models
Base = declarative_base()

class Product(Base):
    """
    SQLAlchemy model for the products table.
    Attributes:
        id (int): Primary key, unique identifier for the product.
        name (str): Name of the product.
        description (str): Description of the product.
        price (float): Price of the product.
        quantity (int): Available quantity in stock.
    """
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)

