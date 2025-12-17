import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database.base import Base, get_db
from app.core.security import get_password_hash
from app.database.models import User

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def auth_headers(client, db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash=get_password_hash("testpass123"),
        role="user",
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    response = client.post(
        "/api/auth/login",
        json={"username": "testuser", "password": "testpass123"},
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_post(client, auth_headers):
    response = client.post(
        "/api/posts",
        json={"title": "Test Post", "content": "This is a test post content"},
        headers=auth_headers,
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Post"
    assert data["content"] == "This is a test post content"


def test_get_posts(client):
    response = client.get("/api/posts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_post(client, auth_headers):
    create_response = client.post(
        "/api/posts",
        json={"title": "Test Post", "content": "This is a test post content"},
        headers=auth_headers,
    )
    post_id = create_response.json()["id"]

    response = client.get(f"/api/posts/{post_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == post_id
    assert data["title"] == "Test Post"


def test_update_post(client, auth_headers):
    create_response = client.post(
        "/api/posts",
        json={"title": "Test Post", "content": "This is a test post content"},
        headers=auth_headers,
    )
    post_id = create_response.json()["id"]

    response = client.put(
        f"/api/posts/{post_id}",
        json={"title": "Updated Post"},
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Post"


def test_delete_post(client, auth_headers):
    create_response = client.post(
        "/api/posts",
        json={"title": "Test Post", "content": "This is a test post content"},
        headers=auth_headers,
    )
    post_id = create_response.json()["id"]

    response = client.delete(f"/api/posts/{post_id}", headers=auth_headers)
    assert response.status_code == 200

    get_response = client.get(f"/api/posts/{post_id}")
    assert get_response.status_code == 404


def test_search_posts(client, auth_headers):
    client.post(
        "/api/posts",
        json={"title": "Python Tutorial", "content": "Learn Python programming"},
        headers=auth_headers,
    )

    response = client.get("/api/posts/search/fulltext?q=Python")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert any("Python" in post["title"] for post in data)

