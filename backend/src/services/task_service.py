from typing import List, Optional
from sqlmodel import select
from uuid import UUID

from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User
from ..utils.exceptions import TaskNotFoundException, UserNotFoundException, UnauthorizedAccessException, DatabaseOperationException


class TaskService:
    """Service class to handle business logic for task operations."""

    def __init__(self, session):
        self.session = session

    def create_task(self, task_data: TaskCreate, user_id: UUID) -> Task:
        """Create a new task for the specified user."""
        try:
            task = Task(
                title=task_data.title,
                description=task_data.description,
                completed=task_data.completed,
                user_id=user_id
            )
            self.session.add(task)
            self.session.commit()
            self.session.refresh(task)
            return task
        except Exception as e:
            raise DatabaseOperationException(f"Failed to create task: {str(e)}")

    def get_tasks(self, user_id: UUID, completed: Optional[bool] = None) -> List[Task]:
        """Retrieve all tasks for the specified user, optionally filtered by completion status."""
        return self.get_tasks_for_user(user_id, completed)

    def get_task(self, task_id: UUID, user_id: UUID) -> Optional[Task]:
        """Retrieve a specific task by ID for the specified user."""
        try:
            query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            task = self.session.exec(query).first()
            return task
        except Exception as e:
            raise DatabaseOperationException(f"Failed to retrieve task: {str(e)}")

    def get_tasks_for_user(self, user_id: UUID, completed: Optional[bool] = None) -> List[Task]:
        """Retrieve all tasks for the specified user, with optional filtering by completion status."""
        try:
            query = select(Task).where(Task.user_id == user_id)

            if completed is not None:
                query = query.where(Task.completed == completed)

            tasks = self.session.exec(query).all()
            return tasks
        except Exception as e:
            raise DatabaseOperationException(f"Failed to retrieve tasks: {str(e)}")

    def update_task(self, task_id: UUID, task_data: TaskUpdate, user_id: UUID) -> Optional[Task]:
        """Update a specific task by ID for the specified user."""
        try:
            task = self.get_task(task_id, user_id)
            if not task:
                return None

            # Update task with new data
            update_data = task_data.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(task, field, value)

            self.session.add(task)
            self.session.commit()
            self.session.refresh(task)
            return task
        except Exception as e:
            raise DatabaseOperationException(f"Failed to update task: {str(e)}")

    def delete_task(self, task_id: UUID, user_id: UUID) -> bool:
        """Delete a specific task by ID for the specified user."""
        try:
            task = self.get_task(task_id, user_id)
            if not task:
                return False

            self.session.delete(task)
            self.session.commit()
            return True
        except Exception as e:
            raise DatabaseOperationException(f"Failed to delete task: {str(e)}")