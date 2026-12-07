from fastapi import APIRouter, Depends, HTTPException, status
from product import schemas, models
from sqlalchemy.orm import Session
from database import get_db
from typing import List
from routers.login import get_current_user
router = APIRouter(prefix ='/product' ,tags=["Products"]) # we can add tags to all routes in this file

@router.post('',status_code=status.HTTP_201_CREATED ) #route , the returned code will be 201 is case POST is done correctly
def add(request: schemas.Product, db:Session = Depends(get_db) , current_user:schemas.Sellers = Depends(get_current_user)):
   new_product = models.Product(name=request.name, description=request.description, price=request.price,seller_id=1)
   db.add(new_product)
   db.commit()
   db.refresh(new_product)
   return new_product

@router.get('/multiple')
def all_products(db:Session=Depends(get_db) , current_user:schemas.Sellers = Depends(get_current_user)):
    products = db.query(models.Product).all()
    return products

@router.get('/{id}',response_model=schemas.ShowProduct) # we will see only name in swagger UI
def product_by_id(id, db:Session=Depends(get_db) , current_user:schemas.Sellers = Depends(get_current_user)):
    product=db.query(models.Product).filter(models.Product.id==id).first()
    if not product:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail='Missing product')
    return product

@router.delete('/{id}')
def delete(id,db:Session=Depends(get_db)):
    db.query(models.Product).filter(models.Product.id==id).delete(synchronize_session=False)
    db.commit()
    return {'message':'Product deleted'}



#-------------------------------------------------------------------------------------------
@router.put('/{id}')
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



@router.put('/Forced/{id}')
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