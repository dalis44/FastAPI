#The Pydantic model in product/schemas.py is needed to define the expected login request:
#It gives FastAPI a clear contract:
#Accepts JSON with username and password.
#Converts values to the declared types.
#Rejects missing fields or invalid data with an HTTP 422 response.
#Generates an interactive request-body form in Swagger UI.
#Provides editor autocomplete and type checking.

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class Product(BaseModel):
  name:str
  description:str
  price:int

class ShowProduct(BaseModel):
  model_config = ConfigDict(from_attributes=True)

  name: str

#Define schema for sellers
class Sellers(BaseModel):
  username:str
  email:str
  password:str

class DisplaySellers(BaseModel):
  model_config = ConfigDict(from_attributes=True)
  username:str
  email:str

class Login(BaseModel):
  username: str = Field(
    examples=["john"],
    description="Username for a test seller account",
  )
  password: str = Field(
    examples=["parola"],
    description="Password for a test seller account",
  )

class Token(BaseModel):
  access_token: str
  token_type: str

class TokenData(BaseModel):
  username: Optional[str] = None