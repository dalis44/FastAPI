
#================================================================================
from fastapi import FastAPI, HTTPException,status
import product.schemas as schemas
from database import engine, SessionLocal
from product import models
from fastapi import Depends
from sqlalchemy.orm import Session
from typing import List
from passlib.context import CryptContext

models.Base.metadata.create_all(engine)
app = FastAPI(
    title="Product API",
    description="This is a Product API", 
    docs_url="/documentationclickhere",
              )

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#let's access database oppen a session 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/product',status_code=status.HTTP_201_CREATED,tags=["Products"] ) #route , the returned code will be 201 is case POST is done correctly
def add(request: schemas.Product, db:Session = Depends(get_db)):
   new_product = models.Product(name=request.name, description=request.description, price=request.price,seller_id=1)
   db.add(new_product)
   db.commit()
   db.refresh(new_product)
   return new_product

@app.get('/products')
def all_products(db:Session=Depends(get_db),tags=["GetProducts"]):
    products = db.query(models.Product).all()
    return products

@app.get('/product/{id}',response_model=schemas.ShowProduct,tags=["Get Products by ID"]) # we will see only name in swagger UI
def product_by_id(id, db:Session=Depends(get_db)):
    product=db.query(models.Product).filter(models.Product.id==id).first()
    if not product:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail='Missing product')
    return product

@app.delete('/product/{id}',tags=["Delete Product"])
def delete(id,db:Session=Depends(get_db)):
    db.query(models.Product).filter(models.Product.id==id).delete(synchronize_session=False)
    db.commit()
    return {'message':'Product deleted'}



#-------------------------------------------------------------------------------------------
@app.put('/product/{id}',tags=["Update Product"])
def UpdateIt(id:int , request:schemas.Product ,db:Session=Depends(get_db)):
    product_query = db.query(models.Product).filter(models.Product.id==id)

    if not product_query.first():
        raise HTTPException(status_code=404,detail='Product not found')

    product_query.update(
        {
            models.Product.name: request.name,
            models.Product.description: request.description,
            models.Product.price: request.price
        },
        synchronize_session=False
    )
    db.commit()
    return{'message':'Product Updated'}



@app.put('/product_Forced/{id}',tags=["Update Product Forced"])
def UpdateModelDump(
    id: int,
    request: schemas.Product,
    db: Session = Depends(get_db)
     ):
    product_query = db.query(models.Product).filter(
        models.Product.id == id
    )

    if not product_query.first():
        raise HTTPException(status_code=404,detail='Product not found')


    product_query.update(
        request.model_dump(),
        synchronize_session=False
    )

    db.commit()

    return {"message": "Product Updated"}

#============================================ Create new Table - Route for seller=============================================
@app.post('/sellers',response_model=schemas.DisplaySellers,status_code=status.HTTP_201_CREATED,tags=["Sellers"]) # password is not displayed in swagger UI
def create_seller(request:schemas.Sellers, db:Session=Depends(get_db)):
    hashed_password = pwd_context.hash(request.password)
    new_seller = models.Seller(username=request.username, email=request.email,password=hashed_password)
    db.add(new_seller)
    db.commit()
    db.refresh(new_seller)
    return new_seller