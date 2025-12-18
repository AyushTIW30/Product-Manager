from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from db import session, engine
import db_model
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db_model.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Welcome to the Python world!"
products = [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=699.99, quantity=25),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=50),
    Product(id=4, name="Monitor", description="4K UHD Monitor", price=399.99, quantity=15),
]
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
def init_db():
    db = session()
    count = db.query(db_model.Product).count()
    if count ==0:
        for product in products:
            db.add(db_model.Product(**product.model_dump()))
        db.commit()
    db.close()

init_db()

@app.get("/products")

def list_products(db: Session = Depends(get_db)):
    return db.query(db_model.Product).all()

@app.get("/products/{product_id}")

def get_product(product_id: int,db: Session = Depends(get_db)):
    db_products = db.query(db_model.Product).filter(db_model.Product.id == product_id).first()
    if db_products:
        return db_products
    return {"error": "Product not found"}

@app.post("/products")
def create_product(product: Product,db: Session = Depends(get_db)):
    db.add(db_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product,db: Session = Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == product_id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.description = updated_product.description
        db_product.price = updated_product.price
        db_product.quantity = updated_product.quantity
        db.commit()
        return db_product
    return {"error": "Product not found"}

@app.delete("/products/{product_id}")
def delete_product(product_id: int,db: Session = Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"error": "Product not found"}