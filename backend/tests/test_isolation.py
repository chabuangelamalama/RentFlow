import os
os.environ.update(DATABASE_URL="sqlite://", SECRET_KEY="t" * 40)

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from app.db.session import Base, get_db
from app.main import app

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
Base.metadata.create_all(engine)

def override_db():
    with Session(engine, expire_on_commit=False) as db:
        yield db

app.dependency_overrides[get_db] = override_db
client = TestClient(app)

def login(email):
    password = "a-long-test-password"
    client.post("/auth/register", json={"email": email, "password": password})
    r = client.post("/auth/login", data={"username": email, "password": password})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}

def test_landlords_cannot_see_each_others_properties():
    a, b = login("a@example.com"), login("b@example.com")
    r = client.post("/properties", json={"name": "Flats", "address": "1 Road"}, headers=a)
    assert r.status_code == 201
    assert client.get(f"/properties/{r.json()['id']}", headers=b).status_code == 404
    assert client.get("/properties", headers=b).json() == []
    assert client.get("/properties").status_code == 401
