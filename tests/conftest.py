import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def authorized_client(client):
    # ۱. ثبت نام کاربر تستی
    user_data = {
        "username": "auth_user",
        "email": "auth@example.com",
        "password": "testuser1111",
    }
    client.post("/auth/register", json=user_data)

    # ۲. لاگین و گرفتن توکن
    login_res = client.post(
        "/auth/login",
        data={"username": user_data["username"], "password": user_data["password"]},
    )
    token = login_res.json()["access_token"]

    # ۳. ست کردن هدر Authorization روی کلاینت
    client.headers = {
        **client.headers,
        "Authorization": f"Bearer {token}",
    }
    return client
