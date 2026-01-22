
"""
main.py
---------
Main FastAPI application for product management.
Includes endpoints for CRUD operations, database initialization, and CORS setup.
"""

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from config import SessionLocal, engine
from sqlalchemy.orm import Session
import database_models

# Initialize FastAPI app
app = FastAPI()

# Enable CORS for all origins and methods
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create all tables in the database if they do not exist
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    """
    Root endpoint that returns a greeting message.
    """
    return "Hello, World!"

# Predefined products for initial database population
products = [
    Product(id=1, name="Laptop", description="A high-end laptop", price=1500.00, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=800.00, quantity=25),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=200.00, quantity=50),
    Product(id=4, name="Monitor", description="4K UHD Monitor", price=400.00, quantity=15),
]

def get_db():
    """
    Dependency that provides a database session and ensures it is closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """
    Initialize the database with predefined products if the table is empty.
    """
    db = SessionLocal()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
    db.close()

# Populate the database with initial data if needed
init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    """
    Retrieve all products from the database.
    Args:
        db (Session): SQLAlchemy database session.
    Returns:
        List of all products.
    """
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a single product by its ID.
    Args:
        product_id (int): ID of the product to retrieve.
        db (Session): SQLAlchemy database session.
    Returns:
        The product if found, otherwise an error message.
    """
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    """
    Add a new product to the database.
    Args:
        product (Product): Product data from the request body.
        db (Session): SQLAlchemy database session.
    Returns:
        The newly created product.
    """
    db_product = database_models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product, db: Session = Depends(get_db)):
    """
    Update an existing product by its ID.
    Args:
        product_id (int): ID of the product to update.
        updated_product (Product): Updated product data.
        db (Session): SQLAlchemy database session.
    Returns:
        The updated product if found, otherwise an error message.
    """
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.description = updated_product.description
        db_product.price = updated_product.price
        db_product.quantity = updated_product.quantity
        db.commit()
        db.refresh(db_product)
        return db_product
    return {"error": "Product not found"}

@app.patch("/products/{product_id}")
def partially_update_product(product_id: int, updated_fields: dict, db: Session = Depends(get_db)):
    """
    Partially update fields of a product by its ID.
    Args:
        product_id (int): ID of the product to update.
        updated_fields (dict): Dictionary of fields to update.
        db (Session): SQLAlchemy database session.
    Returns:
        The updated product if found, otherwise an error message.
    """
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        for key, value in updated_fields.items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
        return db_product
    return {"error": "Product not found"}

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """
    Delete a product by its ID.
    Args:
        product_id (int): ID of the product to delete.
        db (Session): SQLAlchemy database session.
    Returns:
        Success message if deleted, otherwise an error message.
    """
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"error": "Product not found"}
