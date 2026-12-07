from fastapi import APIRouter, Depends, HTTPException, status
from product import schemas, models
from database import get_db
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
router = APIRouter(tags=["LogIn"])
SECRET_KEY = "a856902456a72adb4ba7b9f0f93c7b8c7f6f8223c551e73cce567e69e6520781"
ALGORITHM = "HS256" # TO CREATE A TOKEN WE WILL USE THIS ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = 30 # THE TOKEN WILL EXPIRE AFTER 30 MINUTES
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from product.schemas import TokenData
from jose import JWTError, jwt

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
ouath2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token:str=Depends(ouath2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username:str=payload.get("sub")
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")
        token_data = TokenData(username=username)
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials ") 




@router.post('/login')
def login(request: OAuth2PasswordRequestForm=Depends(), db: Session = Depends(get_db)):
    user = db.query(models.Seller).filter(models.Seller.username == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='User not found')
    if not pwd_context.verify(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Invalid password')

    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt