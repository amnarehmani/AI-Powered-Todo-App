# Todo API Documentation

## Overview
This API provides endpoints for managing tasks in a todo application. All endpoints require JWT authentication and enforce user-specific access.

## Authentication
All API endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt-token>
```

## Base URL
```
http://localhost:8000/api
```

## Endpoints

### 1. Create Task
- **Endpoint**: `POST /users/{user_id}/tasks`
- **Description**: Creates a new task for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (UUID): The ID of the user creating the task
- **Request Body**:
```json
{
  "title": "Task title (required)",
  "description": "Task description (optional)",
  "completed": false
}
```
- **Response**: 201 Created
```json
{
  "id": "task-uuid",
  "title": "Task title",
  "description": "Task description",
  "completed": false,
  "user_id": "user-uuid",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```
- **Errors**:
  - 401: Unauthorized (invalid or missing token)
  - 403: Forbidden (user trying to create task for another user)
  - 422: Validation error (invalid request body)
  - 500: Internal server error

### 2. Get All Tasks
- **Endpoint**: `GET /users/{user_id}/tasks`
- **Description**: Retrieves all tasks for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (UUID): The ID of the user whose tasks to retrieve
- **Query Parameters**:
  - `completed` (boolean, optional): Filter by completion status
  - `limit` (integer, optional): Number of tasks to return (default: 50)
  - `offset` (integer, optional): Number of tasks to skip (default: 0)
- **Response**: 200 OK
```json
[
  {
    "id": "task-uuid",
    "title": "Task title",
    "description": "Task description",
    "completed": false,
    "user_id": "user-uuid",
    "created_at": "2023-01-01T00:00:00",
    "updated_at": "2023-01-01T00:00:00"
  }
]
```
- **Errors**:
  - 401: Unauthorized (invalid or missing token)
  - 403: Forbidden (user trying to access another user's tasks)
  - 500: Internal server error

### 3. Get Single Task
- **Endpoint**: `GET /users/{user_id}/tasks/{task_id}`
- **Description**: Retrieves a specific task by ID for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (UUID): The ID of the user who owns the task
  - `task_id` (UUID): The ID of the task to retrieve
- **Response**: 200 OK
```json
{
  "id": "task-uuid",
  "title": "Task title",
  "description": "Task description",
  "completed": false,
  "user_id": "user-uuid",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```
- **Errors**:
  - 401: Unauthorized (invalid or missing token)
  - 403: Forbidden (user trying to access another user's task)
  - 404: Not found (task does not exist)
  - 500: Internal server error

### 4. Update Task
- **Endpoint**: `PUT /users/{user_id}/tasks/{task_id}`
- **Description**: Updates a specific task by ID for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (UUID): The ID of the user who owns the task
  - `task_id` (UUID): The ID of the task to update
- **Request Body**:
```json
{
  "title": "Updated task title (optional)",
  "description": "Updated task description (optional)",
  "completed": true (optional)
}
```
- **Response**: 200 OK
```json
{
  "id": "task-uuid",
  "title": "Updated task title",
  "description": "Updated task description",
  "completed": true,
  "user_id": "user-uuid",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```
- **Errors**:
  - 401: Unauthorized (invalid or missing token)
  - 403: Forbidden (user trying to update another user's task)
  - 404: Not found (task does not exist)
  - 422: Validation error (invalid request body)
  - 500: Internal server error

### 5. Delete Task
- **Endpoint**: `DELETE /users/{user_id}/tasks/{task_id}`
- **Description**: Deletes a specific task by ID for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (UUID): The ID of the user who owns the task
  - `task_id` (UUID): The ID of the task to delete
- **Response**: 204 No Content
- **Errors**:
  - 401: Unauthorized (invalid or missing token)
  - 403: Forbidden (user trying to delete another user's task)
  - 404: Not found (task does not exist)
  - 500: Internal server error

### 6. Toggle Task Completion
- **Endpoint**: `PATCH /users/{user_id}/tasks/{task_id}/complete`
- **Description**: Toggles the completion status of a specific task for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (UUID): The ID of the user who owns the task
  - `task_id` (UUID): The ID of the task to update
- **Query Parameters**:
  - `completed` (boolean): The new completion status
- **Response**: 200 OK
```json
{
  "id": "task-uuid",
  "title": "Task title",
  "description": "Task description",
  "completed": true,
  "user_id": "user-uuid",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```
- **Errors**:
  - 401: Unauthorized (invalid or missing token)
  - 403: Forbidden (user trying to update another user's task)
  - 404: Not found (task does not exist)
  - 500: Internal server error

## Error Response Format
All error responses follow this format:
```json
{
  "detail": "Error message"
}
```

## Environment Variables
- `DATABASE_URL`: PostgreSQL connection string for Neon Serverless
- `BETTER_AUTH_SECRET`: Secret key for JWT signing
- `JWT_ALGORITHM`: Algorithm used for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time (default: 30)
- `SERVER_HOST`: Host for the server (default: localhost)
- `SERVER_PORT`: Port for the server (default: 8000)
- `ENVIRONMENT`: Environment type (development/production)
- `LOG_LEVEL`: Logging level (default: info)

## Running the Application
1. Install dependencies: `pip install -r requirements.txt`
2. Set environment variables in a `.env` file
3. Run migrations: `alembic upgrade head`
4. Start the server: `uvicorn src.main:app --reload`

## Testing
Run tests with: `pytest`