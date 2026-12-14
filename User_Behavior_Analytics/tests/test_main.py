from fastapi.testclient import TestClient
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from database.database import get_db
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = f"postgresql+psycopg2://postgres:{os.getenv('dc_db_pass')}@localhost:5433/uba"
test_engine = create_engine(
    DATABASE_URL
)
 
TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)
 
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
 
app.dependency_overrides[get_db] = override_get_db

from database.database import _add_tables

client = TestClient(app)

def test_greeting():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}

def test_create_visitor():
    response = client.post("/visitors/", json={"ip_address" : "0.0.3",
    "visits": [{
        "hits": [
        {
            "timestamp": "2026-09-09T12:00:00Z",
            "page_url": "/home"
        },
        {
            "timestamp": "2026-09-09T12:05:00Z",
            "page_url": "/about"
        }
    ]}]})
    assert response.status_code == 200

def test_read_visitors():
    response = client.get("/visitors/")
    assert response.status_code == 200

def test_read_visitor():
    response = client.get("/visitors/1")
    assert response.status_code == 200


def test_read_visits():
    response = client.get("/visits/")
    assert response.status_code == 200

def test_read_visit():
    response = client.get("/visits/1")
    assert response.status_code == 200