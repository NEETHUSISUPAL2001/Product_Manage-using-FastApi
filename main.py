from fastapi import Depends,FastAPI
from models import Product
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal,engine
import database_models
from sqlalchemy.orm import Session

app=FastAPI()

app.add_middleware(
   CORSMiddleware,
   allow_origins=["http://localhost:3000"],
   allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "welcome!"

products = [
    Product(id=1,name="phone",description="samsung phone",price=56.3,quantity=23),
    Product(id=2,name="phone",description="Nokia phone",price=20.9,quantity=13),
    Product(id=3,name="phone",description="Realme phone",price=40.00,quantity=15),
    Product(id=4,name="phone",description="Nothing phone",price=30.3,quantity=5)
]

def get_db():
   db=SessionLocal()
   try:
    yield db
   finally:
      db.close()



def init_db():
   db=SessionLocal()

   count=db.query(database_models.Product).count
   if count==0:
      
      for product in products:
          db.add(database_models.Product(**product.model_dump()))
          db.commit()
    
init_db()


@app.get("/products")
def get_all_prod(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_all_product_by_id(id: int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product.id == id:
         return db_product 
    return "product not found"

@app.post("/products")
def add_prod(Product: Product,db:Session=Depends(get_db)):
    db.add(database_models.Product(**Product.model_dump()))
    db.commit()
    return Product
    

@app.put("/products/{id}")
def update_product(id: int, product: Product,db:Session=Depends(get_db)):
       db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
       if db_product:
           db_product.name=product.name
           db_product.description=product.description
           db_product.price=product.price
           db_product.quantity=product.quantity
           db.commit()
           return "Product updated"
           
       else:
           return "No prod found"    

   
   
@app.delete("/products/{id}")
def delete_product(id: int,db:Session=Depends(get_db)):
   db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
   if db_product:
       db.delete(db_product)
       db.commit()
   else:
       return"prod not found"
   
      
