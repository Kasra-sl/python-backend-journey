import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from passlib.context import CryptContext

from main import app
from database import Base, get_db
from models import User

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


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
def authorized_client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    test_client = TestClient(app)

    # ۱. ثبت‌نام کاربر عادی
    user_data = {
        "username": "auth_user",
        "email": "auth@example.com",
        "password": "testuser1111",
    }
    test_client.post("/auth/register", json=user_data)

    # ۲. لاگین و دریافت توکن
    login_res = test_client.post(
        "/auth/login",
        data={"username": user_data["username"], "password": user_data["password"]},
    )
    token = login_res.json()["access_token"]

    # ۳. ست کردن هدر روی کلاینت مستقل خودِ کاربر عادی
    test_client.headers["Authorization"] = f"Bearer {token}"
    yield test_client
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def admin_client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    test_client = TestClient(app)

    # ساخت کاربر ادمین در دیتابیس تستی
    admin_user = User(
        username="admin_user",
        email="admin@example.com",
        hashed_password=pwd_context.hash("admin_user1111"),
        role="admin",
    )
    db_session.add(admin_user)
    db_session.commit()
    db_session.refresh(admin_user)

    # لاگین ادمین با کلاینت مستقل خودش
    login_res = test_client.post(
        "/auth/login",
        data={
            "username": "admin_user",
            "password": "admin_user1111",
        },
    )
    token = login_res.json()["access_token"]

    # ست کردن هدر ادمین
    test_client.headers["Authorization"] = f"Bearer {token}"
    yield test_client
    app.dependency_overrides.clear()
