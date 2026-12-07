from database import Base
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
class Product(Base):
     __tablename__ = "products"
     id = Column(Integer, primary_key=True, index=True)
     name =  Column(String)
     description = Column(String)
     price = Column(Float)
     #Adding foregn key
     seller_id=Column(Integer, ForeignKey('seller.id')) # this is the name of the table and not the class name , primary key from Seller is used as foreign key in Product table
     # Adding relationship
     creator = relationship("Seller", back_populates="products")

class Seller(Base):
     __tablename__ = 'seller'
     id = Column(Integer,primary_key=True,index=True)
     username = Column(String)
     password=Column(String)
     email = Column(String)
     products = relationship("Product", back_populates="creator") # this is the name of the class and not the table name