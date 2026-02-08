from fastapi import APIRouter, Depends, HTTPException, status, Request
from uuid import UUID
from typing import Optional

from ...models.task import Task, TaskCreate, TaskUpdate
from ...services.task_service import TaskService
from ...services.database_service import get_db_session
from ...config.settings import settings
from ...utils.exceptions import TaskNotFoundException, UnauthorizedAccessException, DatabaseOperationException
from sqlmodel.ext.asyncio.session import AsyncSession


router = APIRouter()


@router.post("/users/{user_id}/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(
    request: Request,
    user_id: UUID,
    task_create: TaskCreate,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Create a new task for the specified user."""
    # Verify that the user_id in the path matches the authenticated user
    # This would typically be validated through middleware that extracts user info from JWT

    # Check if the authenticated user matches the user_id in the path
    if str(user_id) != getattr(request.state, 'user_id', None):
        raise UnauthorizedAccessException()

    task_service = TaskService(db_session)
    try:
        task = task_service.create_task(task_create, user_id)
        return task
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/users/{user_id}/tasks", response_model=list[Task])
async def get_tasks(
    request: Request,
    user_id: UUID,
    completed: Optional[bool] = None,
    limit: int = 50,
    offset: int = 0,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Retrieve all tasks for the specified user."""
    # Verify that the user_id in the path matches the authenticated user
    if str(user_id) != getattr(request.state, 'user_id', None):
        raise UnauthorizedAccessException()

    try:
        task_service = TaskService(db_session)
        tasks = task_service.get_tasks(user_id, completed)
        # Apply pagination
        return tasks[offset:offset + limit]
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/users/{user_id}/tasks/{task_id}", response_model=Task)
async def get_task(
    request: Request,
    user_id: UUID,
    task_id: UUID,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Retrieve a specific task by ID for the specified user."""
    # Verify that the user_id in the path matches the authenticated user
    if str(user_id) != getattr(request.state, 'user_id', None):
        raise UnauthorizedAccessException()

    try:
        task_service = TaskService(db_session)
        task = task_service.get_task(task_id, user_id)
        if not task:
            raise TaskNotFoundException(str(task_id))
        return task
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/users/{user_id}/tasks/{task_id}", response_model=Task)
async def update_task(
    request: Request,
    user_id: UUID,
    task_id: UUID,
    task_update: TaskUpdate,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Update a specific task by ID for the specified user."""
    # Verify that the user_id in the path matches the authenticated user
    if str(user_id) != getattr(request.state, 'user_id', None):
        raise UnauthorizedAccessException()

    try:
        task_service = TaskService(db_session)
        task = task_service.update_task(task_id, task_update, user_id)
        if not task:
            raise TaskNotFoundException(str(task_id))
        return task
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/users/{user_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    request: Request,
    user_id: UUID,
    task_id: UUID,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Delete a specific task by ID for the specified user."""
    # Verify that the user_id in the path matches the authenticated user
    if str(user_id) != getattr(request.state, 'user_id', None):
        raise UnauthorizedAccessException()

    try:
        task_service = TaskService(db_session)
        success = task_service.delete_task(task_id, user_id)
        if not success:
            raise TaskNotFoundException(str(task_id))
        return
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/users/{user_id}/tasks/{task_id}/complete", response_model=Task)
async def toggle_task_completion(
    request: Request,
    user_id: UUID,
    task_id: UUID,
    completed: bool,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Toggle the completion status of a specific task for the specified user."""
    # Verify that the user_id in the path matches the authenticated user
    if str(user_id) != getattr(request.state, 'user_id', None):
        raise UnauthorizedAccessException()

    try:
        task_service = TaskService(db_session)
        task = task_service.get_task(task_id, user_id)
        if not task:
            raise TaskNotFoundException(str(task_id))

        # Update the completion status
        task_update = TaskUpdate(completed=completed)
        updated_task = task_service.update_task(task_id, task_update, user_id)
        return updated_task
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))