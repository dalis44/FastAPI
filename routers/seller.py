from fastapi import APIRouter, Depends, HTTPException, status
from product import schemas, models
from sqlalchemy.orm import Session
from database import get_db
from typing import List
from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter(tags=["Sellers"]) # we can add tags to all routes in this file

@router.post('/sellers',response_model=schemas.DisplaySellers,status_code=status.HTTP_201_CREATED,tags=["Sellers"]) # password is not displayed in swagger UI
def create_seller(request:schemas.Sellers, db:Session=Depends(get_db)):
    hashed_password = pwd_context.hash(request.password)
    new_seller = models.Seller(username=request.username, email=request.email,password=hashed_password)
    db.add(new_seller)
    db.commit()
    db.refresh(new_seller)
    return new_seller