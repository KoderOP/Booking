from sqlalchemy import create_engine 
from sqlalchemy.orm import declarative_base, sessionmaker 

from app.config import ( 
    DB_USER, 
    DB_PASSWORD, 
    DB_HOST, 
    DB_PORT, 
    DB_NAME, 
) 

DATABASE_URL = ( f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}" 
                 f"@{DB_HOST}:{DB_PORT}/{DB_NAME}" 
                ) 
DATABASE_URL = "mysql+pymysql://root:BHARAT@localhost:3306/homestay_db"
engine = create_engine( DATABASE_URL, echo=True ) 

SessionLocal = sessionmaker( autoflush=False, autocommit=False, bind=engine ) 

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()