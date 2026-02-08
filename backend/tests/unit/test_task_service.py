import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from sqlmodel.ext.asyncio.session import AsyncSession
from uuid import UUID
import uuid

from src.models.task import Task, TaskCreate, TaskUpdate
from src.services.task_service import TaskService
from src.utils.exceptions import TaskNotFoundException, UnauthorizedAccessException, DatabaseOperationException


@pytest.fixture
def mock_session():
    """Create a mock database session."""
    session = AsyncMock(spec=AsyncSession)
    session.add = MagicMock()
    session.commit = AsyncMock()
    session.refresh = AsyncMock()
    session.exec = AsyncMock()
    session.delete = MagicMock()
    return session


@pytest.fixture
def task_service(mock_session):
    """Create a task service instance with mocked session."""
    return TaskService(session=mock_session)


@pytest.fixture
def sample_user_id():
    """Generate a sample user ID."""
    return uuid.uuid4()


@pytest.fixture
def sample_task_id():
    """Generate a sample task ID."""
    return uuid.uuid4()


@pytest.fixture
def sample_task(sample_user_id, sample_task_id):
    """Create a sample task object."""
    return Task(
        id=sample_task_id,
        title="Sample Task",
        description="Sample Description",
        completed=False,
        user_id=sample_user_id
    )


def test_create_task_success(task_service, mock_session, sample_user_id):
    """Test successful task creation."""
    task_create = TaskCreate(
        title="New Task",
        description="New Description",
        completed=False
    )
    
    # Call the method
    result = task_service.create_task(task_create, sample_user_id)
    
    # Assertions
    assert result.title == task_create.title
    assert result.description == task_create.description
    assert result.completed == task_create.completed
    assert result.user_id == sample_user_id
    
    # Verify session methods were called
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()
    mock_session.refresh.assert_called_once()


def test_create_task_database_error(task_service, mock_session, sample_user_id):
    """Test task creation when database operation fails."""
    task_create = TaskCreate(
        title="New Task",
        description="New Description",
        completed=False
    )
    
    # Make session.add raise an exception
    mock_session.add.side_effect = Exception("Database error")
    
    # Expect DatabaseOperationException to be raised
    with pytest.raises(DatabaseOperationException):
        task_service.create_task(task_create, sample_user_id)


def test_get_task_success(task_service, mock_session, sample_task, sample_task_id, sample_user_id):
    """Test successful task retrieval."""
    # Mock the session.exec method to return the sample task
    mock_session.exec.return_value.first.return_value = sample_task
    
    # Call the method
    result = task_service.get_task(sample_task_id, sample_user_id)
    
    # Assertions
    assert result == sample_task
    mock_session.exec.assert_called_once()


def test_get_task_not_found(task_service, mock_session, sample_task_id, sample_user_id):
    """Test getting a task that doesn't exist."""
    # Mock the session.exec method to return None
    mock_session.exec.return_value.first.return_value = None
    
    # Call the method
    result = task_service.get_task(sample_task_id, sample_user_id)
    
    # Assertions
    assert result is None


def test_get_tasks_for_user_success(task_service, mock_session, sample_user_id):
    """Test successful retrieval of all tasks for a user."""
    sample_tasks = [
        Task(id=uuid.uuid4(), title="Task 1", description="Desc 1", completed=False, user_id=sample_user_id),
        Task(id=uuid.uuid4(), title="Task 2", description="Desc 2", completed=True, user_id=sample_user_id)
    ]
    
    # Mock the session.exec method to return the sample tasks
    mock_exec_result = MagicMock()
    mock_exec_result.all.return_value = sample_tasks
    mock_session.exec.return_value = mock_exec_result
    
    # Call the method
    result = task_service.get_tasks_for_user(sample_user_id)
    
    # Assertions
    assert result == sample_tasks
    assert len(result) == 2
    mock_session.exec.assert_called_once()


def test_update_task_success(task_service, mock_session, sample_task, sample_task_id, sample_user_id):
    """Test successful task update."""
    # Mock the get_task method to return the sample task
    with patch.object(task_service, 'get_task', return_value=sample_task):
        task_update = TaskUpdate(title="Updated Title", completed=True)
        
        # Call the method
        result = task_service.update_task(sample_task_id, task_update, sample_user_id)
        
        # Assertions
        assert result == sample_task
        assert result.title == "Updated Title"
        assert result.completed is True
        
        # Verify session methods were called
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()
        mock_session.refresh.assert_called_once()


def test_update_task_not_found(task_service, mock_session, sample_task_id, sample_user_id):
    """Test updating a task that doesn't exist."""
    # Mock the get_task method to return None
    with patch.object(task_service, 'get_task', return_value=None):
        task_update = TaskUpdate(title="Updated Title", completed=True)
        
        # Call the method
        result = task_service.update_task(sample_task_id, task_update, sample_user_id)
        
        # Assertions
        assert result is None
        # Verify session methods were not called since task wasn't found
        mock_session.add.assert_not_called()
        mock_session.commit.assert_not_called()
        mock_session.refresh.assert_not_called()


def test_delete_task_success(task_service, mock_session, sample_task, sample_task_id, sample_user_id):
    """Test successful task deletion."""
    # Mock the get_task method to return the sample task
    with patch.object(task_service, 'get_task', return_value=sample_task):
        # Call the method
        result = task_service.delete_task(sample_task_id, sample_user_id)
        
        # Assertions
        assert result is True
        mock_session.delete.assert_called_once_with(sample_task)
        mock_session.commit.assert_called_once()


def test_delete_task_not_found(task_service, mock_session, sample_task_id, sample_user_id):
    """Test deleting a task that doesn't exist."""
    # Mock the get_task method to return None
    with patch.object(task_service, 'get_task', return_value=None):
        # Call the method
        result = task_service.delete_task(sample_task_id, sample_user_id)
        
        # Assertions
        assert result is False
        mock_session.delete.assert_not_called()
        mock_session.commit.assert_not_called()