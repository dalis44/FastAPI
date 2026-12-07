#configuration code for setting up a database
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine('sqlite:///./products.db')
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

#let's access database oppen a session 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()