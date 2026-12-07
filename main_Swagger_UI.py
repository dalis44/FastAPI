import uuid

from fastapi import FastAPI, Form
#Field for metadata is used to add extra information about the model fields, 
# such as default values, validation rules, and metadata. It allows you to 
# customize the behavior of the fields in your Pydantic models.
from pydantic import BaseModel , Field, HttpUrl
from  typing import List, Set # This List allows us to defin accepted types as a list attributes 
from uuid import UUID
from datetime import date, datetime, time, timedelta
app = FastAPI()

#decorator   {"nume": "Pară", "pret": 3}
@app.get('/')
def home():
  return {'message': "Salut API-ul functioneaza!"}


#http://127.0.0.1:8000/newproducts?id=10&price=12
#querry params
@app.get('/newproducts')
def newproducts(id:int,price:int):
   return{f'Product nr {id} and price : {price}'}

#http://127.0.0.1:8000/newproductsdefault
#Required(by default) querry params
@app.get('/newproductsdefault')
def newproducts(id:int = None,price:int = 0):
   return{f'Product nr {id} and price : {price}'}

#http://127.0.0.1:8000/pathandquerryparams/10/comments?userid=100
#querry and path params
@app.get('/pathandquerryparams/{newid}/comments')
def pathandquerrypar(newid:int ,userid:int):
   return{f'User id is {userid} and new id is {newid}'}


#=============================================POST REQUESTS========================================
class Profile(BaseModel):
    name:str
    age:int
    email:str

class Image(BaseModel):
   name:str
   url:HttpUrl

class Product(BaseModel):
    name: str = Field(..., examples=['iPhone', 'Samsung Galaxy'], description="Name of the product")
    price: float = Field(gt=0,description="Price must be greater than zero")
    discount: int=Field(default=0,examples=[10],description="Discount percentage for the product")
    discounted_price:int =Field(...,examples=[989])
    ExList: List[str]=[]
    Tags: Set[str]=Field(default = set(), examples=[["Phones","Electronics","Electronics"]])
    Images:List[Image] =Field(...,examples= [{"name": "Image 1", "url": "http://example.com/image1.jpg"},
                                            {"name": "Image 2", "url": "http://example.com/image2.jpg"}])
    # model_config = {
    #     "json_schema_extra": {
    #         "example": {
    #             "name": "Product 1",
    #             "price": 10.99,
    #             "discount": 20,
    #             "discounted_price": 8.79,
    #             "ExList": ["example1", "example2"],
    #             "Tags": ["tag1", "tag2"],
    #             "Images": [
    #                 {"name": "Image 1", "url": "http://example.com/image1.jpg"},
    #                 {"name": "Image 2", "url": "http://example.com/image2.jpg"}
    #             ]
    #         }
    #     }
    # }

class Offer(BaseModel):
    name:str
    description:str
    products:List[Product]

class User(BaseModel):
   username:str
   email:str

class Event(BaseModel):
   event_id: UUID
   start_date: date
   start_time: datetime
   repeat_time: time
   execute_after:timedelta


@app.post('/login')
def Login(username:str=Form(...), password:str=Form(...)):
   return{"username":username , "password":password}

@app.post('/addevent')
def addevent(event:Event):
   return event

@app.post('/adduser') # route
def adduser(profile : Profile):
    return profile

@app.post('/addproduct')
def addproduct(product : Product):
    product.discounted_price = product.price - product.discount * product.price / 100
    return product

@app.post('/addproduct_PQparams/{product_id}')
def addproduct(product : Product,product_id:int , category : str = None):
    product.discounted_price = product.price - product.discount * product.price / 100
    return {'product_id': product_id, "category": category, 'product':product}


@app.post('/purchase')
def purchase(user:User, product:Product):
   return{'user':user , 'product':product}
   

# let's handle a POST request
@app.post('/mesaj') #route
def primeste_mesaj(mesaj: dict):
    print('Am primit datele print')
    return {"status": "Am primit datele"}


@app.post('/addoffers')
def addoffers(offer:Offer):
   return {offer}
   
#=============================================PUT REQUESTS========================================
produse = {
    1: {"nume": "Măr", "pret": 2.5}
}

@app.put("/produse/{produs_id}")
def update_product(produs_id: int, new_prod: dict):
  produse[produs_id] = new_prod
  return produse[produs_id]

@app.patch("/produse/{produs_id}")
def update_partial_product(produs_id: int, new_prod: dict):
  if produs_id in produse:
    produse[produs_id].update(new_prod)
    return produse[produs_id]
  else:
    return {"error": "Produsul nu a fost găsit"}

@app.delete("/produse/{produs_id}")
def sterge_produs(produs_id: int):
    produs_sters = produse.pop(produs_id, None)
    return {"produs_sters": produs_sters}

@app.get("/produse")
def listeaza_produse():
    return produse

#--------------------------------------------
@app.patch("/produse/{produs_id}/{categorie_id}")
def update_partial_product(
    produs_id: int,
    categorie_id: int,
    new_prod: dict
):
    return {
        "produs_id": produs_id,
        "categorie_id": categorie_id
    }
	
@app.patch("/magazine/{magazin_id}/categorii/{categorie_id}/produse/{produs_id}")
def update_partial_product(
    magazin_id: int,
    categorie_id: int,
    produs_id: int,
    new_prod: dict
):pass


#================================================================================
