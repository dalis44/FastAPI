
#================================================================================
from fastapi import FastAPI
from database import engine
from product import models
from routers import product, seller, login

app = FastAPI(
    title="Product API",
    description="This is a Product API", 
    docs_url="/documentationclickhere",
              )

models.Base.metadata.create_all(engine)

app.include_router(product.router) 
app.include_router(seller.router) 
app.include_router(login.router) 