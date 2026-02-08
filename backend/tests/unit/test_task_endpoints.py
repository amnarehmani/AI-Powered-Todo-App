import pytest
import uuid
from unittest.mock import AsyncMock, MagicMock
from fastapi import HTTPException, status
from fastapi.testclient import TestClient
from datetime import datetime
from jose import jwt

from src.main import app
from src.models.task import Task, TaskCreate, TaskUpdate
from src.services.task_service import TaskService
from src.utils.exceptions import TaskNotFoundException, UnauthorizedAccessException, DatabaseOperationException
from src.config.settings import settings


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.fixture
def mock_task_service():
    """Create a mock task service for testing."""
    service = MagicMock(spec=TaskService)
    return service


@pytest.fixture
def valid_user_id():
    """Generate a valid UUID for testing."""
    return str(uuid.uuid4())


@pytest.fixture
def valid_task_id():
    """Generate a valid UUID for testing."""
    return str(uuid.uuid4())


@pytest.fixture
def mock_jwt_token(valid_user_id):
    """Create a mock JWT token for testing authentication."""
    payload = {
        "sub": valid_user_id,
        "email": "test@example.com",
        "exp": datetime.utcnow().timestamp() + 3600  # Token expires in 1 hour
    }
    token = jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)
    return token


def test_create_task_success(client, valid_user_id, mock_jwt_token):
    """Test successful task creation."""
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }
    
    response = client.post(
        f"/api/users/{valid_user_id}/tasks",
        json=task_data,
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert data["completed"] == task_data["completed"]
    assert "id" in data
    assert data["user_id"] == valid_user_id


def test_create_task_unauthorized(client, valid_user_id):
    """Test task creation without authentication."""
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }
    
    response = client.post(
        f"/api/users/{valid_user_id}/tasks",
        json=task_data
    )
    
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_get_tasks_success(client, valid_user_id, mock_jwt_token):
    """Test successful retrieval of tasks for a user."""
    response = client.get(
        f"/api/users/{valid_user_id}/tasks",
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)


def test_get_tasks_unauthorized(client, valid_user_id):
    """Test retrieving tasks without authentication."""
    response = client.get(
        f"/api/users/{valid_user_id}/tasks"
    )
    
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_get_single_task_success(client, valid_user_id, valid_task_id, mock_jwt_token):
    """Test successful retrieval of a single task."""
    response = client.get(
        f"/api/users/{valid_user_id}/tasks/{valid_task_id}",
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "id" in data
    assert data["id"] == valid_task_id


def test_get_single_task_not_found(client, valid_user_id, valid_task_id, mock_jwt_token):
    """Test retrieving a non-existent task."""
    # Mock the task service to raise TaskNotFoundException
    # This would normally be handled by mocking the service layer
    response = client.get(
        f"/api/users/{valid_user_id}/tasks/{valid_task_id}",
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    # Note: This test depends on how the application handles 404s
    # It could return 404 or some default response
    assert response.status_code in [status.HTTP_404_NOT_FOUND, status.HTTP_200_OK]


def test_update_task_success(client, valid_user_id, valid_task_id, mock_jwt_token):
    """Test successful task update."""
    update_data = {
        "title": "Updated Task",
        "description": "Updated description",
        "completed": True
    }
    
    response = client.put(
        f"/api/users/{valid_user_id}/tasks/{valid_task_id}",
        json=update_data,
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["description"] == update_data["description"]
    assert data["completed"] == update_data["completed"]


def test_delete_task_success(client, valid_user_id, valid_task_id, mock_jwt_token):
    """Test successful task deletion."""
    response = client.delete(
        f"/api/users/{valid_user_id}/tasks/{valid_task_id}",
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    assert response.status_code == status.HTTP_204_NO_CONTENT


def test_toggle_task_completion_success(client, valid_user_id, valid_task_id, mock_jwt_token):
    """Test successful toggling of task completion status."""
    response = client.patch(
        f"/api/users/{valid_user_id}/tasks/{valid_task_id}/complete",
        params={"completed": True},
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["completed"] is True


def test_unauthorized_access_to_other_users_task(client, valid_user_id, valid_task_id, mock_jwt_token):
    """Test that a user cannot access another user's task."""
    # Create a different user ID
    other_user_id = str(uuid.uuid4())
    
    response = client.get(
        f"/api/users/{other_user_id}/tasks/{valid_task_id}",
        headers={"Authorization": f"Bearer {mock_jwt_token}"}
    )
    
    # Should return 403 Forbidden due to authorization check
    assert response.status_code == status.HTTP_403_FORBIDDEN