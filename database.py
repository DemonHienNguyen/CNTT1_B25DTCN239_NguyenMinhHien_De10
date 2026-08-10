from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from fastapi import Depends
from typing import Annotated

DATABASE_URL = "mysql+pymysql://root:12345678@127.0.0.1:3306/movie_ticket_db"

engine = create_engine(DATABASE_URL)

Base = declarative_base()

SesisonLocal = sessionmaker(autoflush=False, autocommit = False, bind= engine)

def get_db():
    db  = SesisonLocal()
    try:
        yield db 
    finally: 
        db.close()
        
def create_all ():
    Base.metadata.create_all(bind = engine)
    
DataBase = Annotated[Session, Depends(get_db)]