from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os
import psycopg2

load_dotenv()

DATABASE_URL = f"postgresql+psycopg2://{os.getenv('dc_db_user')}:{os.getenv('dc_db_pass')}@{os.getenv('dc_db_host')}:5432/{os.getenv('dc_db_name')}"

engine = create_engine(DATABASE_URL)

#URL_DATABASE = f"{os.getenv('DC_DATABASE')}"
#engine = create_engine(URL_DATABASE)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def _add_tables():
    return Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def get_connection():
    #return psycopg2.connect(host = os.getenv('db_host'), database=os.getenv("db_name"), user=os.getenv("db_user"), password=os.getenv("db_pass"))
    return psycopg2.connect(host = os.getenv('dc_db_host'), database=os.getenv("dc_db_name"), user=os.getenv("dc_db_user"), password=os.getenv("dc_db_pass"))