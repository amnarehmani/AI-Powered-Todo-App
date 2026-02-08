import pytest
from src.models.task import Task, TaskCreate, TaskUpdate


def test_task_creation():
    """Test creating a task model instance."""
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False,
        "user_id": "123e4567-e89b-12d3-a456-426614174000"  # Example UUID
    }
    
    task = Task(**task_data)
    
    assert task.title == "Test Task"
    assert task.description == "This is a test task"
    assert task.completed is False
    assert str(task.user_id) == "123e4567-e89b-12d3-a456-426614174000"


def test_task_create_schema():
    """Test the TaskCreate schema."""
    task_create_data = {
        "title": "New Task",
        "description": "Task description",
        "completed": False
    }
    
    task_create = TaskCreate(**task_create_data)
    
    assert task_create.title == "New Task"
    assert task_create.description == "Task description"
    assert task_create.completed is False


def test_task_update_schema():
    """Test the TaskUpdate schema."""
    task_update_data = {
        "title": "Updated Task",
        "completed": True
    }
    
    task_update = TaskUpdate(**task_update_data)
    
    assert task_update.title == "Updated Task"
    assert task_update.completed is True
    # Verify that description is optional and not set
    assert task_update.description is None