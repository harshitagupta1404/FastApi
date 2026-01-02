from fastapi import FastAPI,Depends
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

# This will create table
database_models.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
    Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]

app.add_middleware(
    CORSMiddleware,
    # allows reading things from other origin
    allow_origins = ["http://localhost:3000"],
    # allow editing resources from other origin
    allow_methods = ["*"]
)

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count=db.query(database_models.Product).count
    if count==0:
        for product in products:
            # model_dump returns a dict and ** unpacks the dict to key value pair
            db.add(database_models.Product(**product.model_dump()))
    db.commit()

init_db()

@app.get('/')
def greet():
    return("Welcome")

# if the method needs an object, it can tell FastAPI and it will inject that to the methods``
@app.get('/products')
def get_all_products(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return db_products
    # return products

@app.get('/product/{id}')
def get_product_by_id(id:int, db:Session=Depends(get_db)):
        # return list(filter(lambda x:x.id==id,products))[0]
        db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
        if db_product:
            return db_product
        else:
            return 'Product not found' 

@app.post('/products')
def add_product(product:Product, db:Session=Depends(get_db)):
    # products.append(product)
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put('/products/{id}')
def update_product(id:int, product:Product, db:Session=Depends(get_db)):
    # for i in range(len(products)):
    #     if products[i].id==product.id:
    #         products[i]=product
    #         return ("Product updated successfully",products[i])
    # return "No product found"
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated successfully"
    else:
        return "No product found"

@app.delete('/products/{id}')
def delete_product(id:int, db:Session=Depends(get_db)):
    # for i in range(len(products)):
    #     if products[i].id==id:
    #         del products[i]
    #         return ("Product deleted")
    # return "No product found"
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return ("Product deleted")
    else:
        return "No product found"