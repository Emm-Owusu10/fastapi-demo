from fastapi import Depends, FastAPI 
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Allow all origins (you can specify specific origins if needed)
    allow_methods=["*"] # Allow all HTTP methods

)

database_models.Base.metadata.create_all(bind=engine)
@app.get("/") # Root endpoint

def greet():
    return "Welcome to Flip Track!"

products = [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=499.99, quantity=20),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=15),
    Product(id=4, name="Smartwatch", description="A smartwatch with various features", price=299.99, quantity=25)
]

def get_db():
    db = SessionLocal() # Create a new database session
    try: 
        yield db
    finally:
        db.close() # Ensure the database session is closed after use

# database storage
def init_db():
    db = SessionLocal()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in products:
             db.add(database_models.Product(**product.model_dump())) # Unpacking the Product model to match the database model
    
        db.commit()

init_db()



@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):

    db_products = db.query(database_models.Product).all()

    return db_products


# Endpoint to retrieve a product by its ID
@app.get("/products/{id}")
def get_product_by_id(id: int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

# Endpoint to add a new product to the inventory
@app.post("/products")
def add_product(product: Product, db:Session = Depends(get_db)):
     db.add(database_models.Product(**product.model_dump()))
     db.commit()
     return {"message": "Product added successfully", "product": product}

# Endpoint to update an existing product
@app.put("/products/{id}")
def update_product(id: int, product: Product, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return {"message": "Product updated successfully", "product": product}
    else:        
        return {"error": "Product not found"}

#Endpoint to delete a product from the inventory
@app.delete("/products/{id}")
def delete_product(id: int, db:Session = Depends(get_db)):
     db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
     if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
     else:
        return {"error": "Product not found"}