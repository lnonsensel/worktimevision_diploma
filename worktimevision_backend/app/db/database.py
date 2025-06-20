from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import os
from dotenv import load_dotenv

load_dotenv('.env')
DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_URL_BACKUP = os.getenv("DATABASE_URL_BACKUP")
engine = create_engine(DATABASE_URL)
engine_backup = create_engine(DATABASE_URL_BACKUP)
Base = declarative_base()
SessionLocal = None
def create_db():
    global SessionLocal
    global engine
    global engine_backup
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        Base.metadata.create_all(bind=engine_backup)
        engine = engine_backup
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

