import pytest
import uuid
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi import HTTPException, status
from fastapi.testclient import TestClient
from datetime import datetime, timedelta
from jose import jwt

from src.main import app
from src.models.user import User, UserCreate
from src.models.refresh_token import RefreshToken
from src.services.auth_service import AuthService
from src.config.settings import settings
from src.utils.exceptions import DuplicateUserException, InvalidCredentialsException


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.fixture
def mock_session():
    """Create a mock database session."""
    session = AsyncMock()
    session.exec = AsyncMock()
    session.add = MagicMock()
    session.commit = AsyncMock()
    session.refresh = AsyncMock()
    return session


@pytest.fixture
def mock_auth_service(mock_session):
    """Create a mock auth service."""
    service = AuthService(session=mock_session)
    return service


@pytest.fixture
def valid_user_data():
    """Valid user registration data."""
    return {
        "email": "test@example.com",
        "password": "securePassword123",
        "first_name": "John",
        "last_name": "Doe"
    }


@pytest.fixture
def valid_login_data():
    """Valid user login data."""
    return {
        "email": "test@example.com",
        "password": "securePassword123"
    }


@pytest.fixture
def mock_user():
    """Create a mock user object."""
    user = User(
        id=uuid.uuid4(),
        email="test@example.com",
        first_name="John",
        last_name="Doe",
        hashed_password="$2b$12$example_hashed_password",
        created_at=datetime.utcnow()
    )
    return user


def test_register_user_success(client, valid_user_data, mock_user):
    """Test successful user registration."""
    with patch('src.services.auth_service.AuthService.create_user', return_value=mock_user) as mock_create_user, \
         patch('src.services.auth_service.AuthService.create_access_token', return_value="mock_access_token") as mock_create_access_token, \
         patch('src.services.auth_service.AuthService.create_refresh_token') as mock_create_refresh_token:
        
        # Mock the refresh token object
        mock_refresh_token = RefreshToken(
            id=uuid.uuid4(),
            token="mock_refresh_token",
            user_id=mock_user.id,
            expires_at=datetime.utcnow() + timedelta(days=7)
        )
        mock_create_refresh_token.return_value = mock_refresh_token
        
        response = client.post("/auth/register", json=valid_user_data)
        
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        
        assert data["success"] is True
        assert data["message"] == "Registration successful"
        assert "token" in data["data"]
        assert "refresh_token" in data["data"]
        assert data["data"]["user"]["email"] == valid_user_data["email"]


def test_register_duplicate_user(client, valid_user_data):
    """Test registration with duplicate email."""
    with patch('src.services.auth_service.AuthService.create_user', side_effect=DuplicateUserException(valid_user_data["email"])):
        response = client.post("/auth/register", json=valid_user_data)
        
        assert response.status_code == status.HTTP_409_CONFLICT
        data = response.json()
        
        assert data["success"] is False
        assert data["error"]["code"] == "AUTH_003"


def test_login_success(client, valid_login_data, mock_user):
    """Test successful user login."""
    with patch('src.services.auth_service.AuthService.authenticate_user', return_value=mock_user) as mock_authenticate_user, \
         patch('src.services.auth_service.AuthService.create_access_token', return_value="mock_access_token") as mock_create_access_token, \
         patch('src.services.auth_service.AuthService.create_refresh_token') as mock_create_refresh_token:
        
        # Mock the refresh token object
        mock_refresh_token = RefreshToken(
            id=uuid.uuid4(),
            token="mock_refresh_token",
            user_id=mock_user.id,
            expires_at=datetime.utcnow() + timedelta(days=7)
        )
        mock_create_refresh_token.return_value = mock_refresh_token
        
        response = client.post("/auth/login", json=valid_login_data)
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        
        assert data["success"] is True
        assert data["message"] == "Login successful"
        assert "token" in data["data"]
        assert "refresh_token" in data["data"]
        assert data["data"]["user"]["email"] == valid_login_data["email"]


def test_login_invalid_credentials(client, valid_login_data):
    """Test login with invalid credentials."""
    with patch('src.services.auth_service.AuthService.authenticate_user', return_value=None):
        response = client.post("/auth/login", json=valid_login_data)
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        data = response.json()
        
        assert data["success"] is False
        assert data["error"]["code"] == "AUTH_004"


def test_get_profile_authenticated(client, mock_user):
    """Test getting user profile when authenticated."""
    # Create a valid JWT token
    token_data = {
        "sub": str(mock_user.id),
        "email": mock_user.email,
        "exp": datetime.utcnow() + timedelta(minutes=30)
    }
    token = jwt.encode(token_data, settings.secret_key, algorithm=settings.algorithm)
    
    with patch('src.services.auth_service.AuthService.get_user_by_id', return_value=mock_user):
        response = client.get("/auth/profile", headers={"Authorization": f"Bearer {token}"})
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        
        assert data["success"] is True
        assert data["data"]["user"]["id"] == str(mock_user.id)
        assert data["data"]["user"]["email"] == mock_user.email


def test_get_profile_unauthenticated(client):
    """Test getting user profile without authentication."""
    response = client.get("/auth/profile")
    
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_logout_success(client):
    """Test successful logout."""
    # This test would require a valid refresh token to be sent in the request
    logout_data = {"refresh_token": "some_valid_refresh_token"}
    
    response = client.post("/auth/logout", json=logout_data)
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    
    assert data["success"] is True
    assert data["message"] == "Logout successful"


def test_refresh_token_success(client, mock_user):
    """Test successful token refresh."""
    with patch('src.services.auth_service.AuthService.validate_refresh_token') as mock_validate, \
         patch('src.services.auth_service.AuthService.get_user_by_id', return_value=mock_user) as mock_get_user, \
         patch('src.services.auth_service.AuthService.create_access_token', return_value="new_access_token") as mock_create_access, \
         patch('src.services.auth_service.AuthService.create_refresh_token') as mock_create_refresh, \
         patch('src.services.auth_service.AuthService.revoke_refresh_token', return_value=True) as mock_revoke:
        
        # Mock the refresh token object
        mock_refresh_token = RefreshToken(
            id=uuid.uuid4(),
            token="valid_refresh_token",
            user_id=mock_user.id,
            expires_at=datetime.utcnow() + timedelta(days=7)
        )
        mock_validate.return_value = mock_refresh_token
        new_refresh_token = RefreshToken(
            id=uuid.uuid4(),
            token="new_refresh_token",
            user_id=mock_user.id,
            expires_at=datetime.utcnow() + timedelta(days=7)
        )
        mock_create_refresh.return_value = new_refresh_token
        
        response = client.post("/auth/refresh", json={"refresh_token": "valid_refresh_token"})
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        
        assert data["success"] is True
        assert data["message"] == "Token refreshed successfully"
        assert "token" in data["data"]
        assert "refresh_token" in data["data"]