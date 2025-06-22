from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import os
from dotenv import load_dotenv

load_dotenv('.env')
DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_URL_ALTER = os.getenv("DATABASE_URL_ALTER")
DATABASE_URL_BACKUP = os.getenv("DATABASE_URL_BACKUP")

engine = create_engine(DATABASE_URL)
engine_alter = create_engine(DATABASE_URL_ALTER)
engine_backup = create_engine(DATABASE_URL_BACKUP)

Base = declarative_base()
SessionLocal = None
def create_db():
    global SessionLocal
    global engine
    global engine_alter
    global engine_backup
    try:
        Base.metadata.create_all(bind=engine)
        print('Using default database')
    except Exception as e:
        pass
    try:
        Base.metadata.create_all(bind=engine_backup)
        engine = engine_backup
        print('Using backup database')
    except Exception as e:
        pass
    try:
        Base.metadata.create_all(bind=engine_alter)
        engine = engine_alter
        print('Using alter database')
    except Exception as e:
        pass
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

