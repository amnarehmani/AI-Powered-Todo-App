# Data Model: Todo Full-Stack Web Application – Frontend & API Client

## Overview
This document defines the data models used in the frontend application, based on the entities identified in the feature specification.

## Key Entities

### User
Represents an individual user of the application with unique authentication credentials and personal tasks.

**Fields**:
- `id` (string): Unique identifier for the user
- `email` (string): User's email address (used for login)
- `name` (string): User's display name
- `createdAt` (Date): Timestamp when the user account was created
- `updatedAt` (Date): Timestamp when the user account was last updated

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Name must be between 1 and 100 characters

### Task
Represents a to-do item owned by a specific user, with properties like title, description, completion status, and creation/modification timestamps.

**Fields**:
- `id` (string): Unique identifier for the task
- `title` (string): Title of the task (required)
- `description` (string): Detailed description of the task (optional)
- `completed` (boolean): Whether the task is completed (default: false)
- `userId` (string): ID of the user who owns this task
- `createdAt` (Date): Timestamp when the task was created
- `updatedAt` (Date): Timestamp when the task was last updated
- `completedAt` (Date | null): Timestamp when the task was marked as completed (null if not completed)

**Validation Rules**:
- Title must be between 1 and 200 characters
- Description must be no more than 1000 characters
- userId must correspond to an existing user
- completedAt must be null if completed is false

### Authentication Session
Represents the current logged-in state of a user, including their JWT token and user information.

**Fields**:
- `token` (string): JWT token for authentication
- `user` (User): User object containing user information
- `expiresAt` (Date): Timestamp when the token expires
- `refreshToken` (string | null): Refresh token for extending session (optional)

**Validation Rules**:
- Token must be a valid JWT format
- User must be a valid User object
- expiresAt must be in the future
- refreshToken must be valid if provided

## State Transitions

### Task State Transitions
- **Incomplete → Complete**: When user toggles task completion status to complete
- **Complete → Incomplete**: When user toggles task completion status to incomplete

### Authentication Session Transitions
- **Logged Out → Logged In**: When user successfully authenticates
- **Logged In → Logged Out**: When user logs out or session expires

## Relationships

### User → Task
- One-to-Many relationship
- A user can own many tasks
- Each task belongs to exactly one user
- When a user is deleted, their tasks should also be deleted (cascade deletion)

## API Response Structures

### Task List Response
```typescript
{
  tasks: Task[],
  totalCount: number,
  currentPage: number,
  totalPages: number
}
```

### Single Task Response
```typescript
{
  task: Task
}
```

### Authentication Response
```typescript
{
  session: AuthenticationSession,
  user: User
}
```

### Error Response
```typescript
{
  error: {
    code: string,
    message: string,
    details?: any
  }
}
```