# Data Model: Todo REST API Backend

## Overview
This document defines the data model for the Todo REST API Backend, including entity definitions, relationships, validation rules, and state transitions.

## Entities

### Task Entity
Represents a user's todo item with properties like title, description, completion status, and ownership information.

**Fields:**
- `id` (UUID/Integer): Unique identifier for the task (primary key)
- `title` (String, required): Title of the task (max 255 characters)
- `description` (Text, optional): Detailed description of the task
- `completed` (Boolean): Flag indicating whether the task is completed (default: false)
- `user_id` (UUID/Integer): Foreign key linking to the user who owns the task
- `created_at` (DateTime): Timestamp of when the task was created (auto-generated)
- `updated_at` (DateTime): Timestamp of when the task was last updated (auto-generated)

**Validation Rules:**
- Title must not be empty
- Title must be between 1 and 255 characters
- User ID must correspond to an existing user
- Completed flag must be a boolean value

**Relationships:**
- Belongs to one User (many-to-one relationship)

### User Entity
Represents an authenticated user identified by a unique ID extracted from the security token.

**Fields:**
- `id` (UUID/Integer): Unique identifier for the user (primary key)
- `email` (String): User's email address (unique)
- `created_at` (DateTime): Timestamp of when the user account was created
- `updated_at` (DateTime): Timestamp of when the user account was last updated

**Validation Rules:**
- Email must be a valid email format
- Email must be unique across all users

**Relationships:**
- Has many Tasks (one-to-many relationship)

## State Transitions

### Task State Transitions
- **Incomplete → Complete**: When a user marks a task as completed via the PATCH /complete endpoint
- **Complete → Incomplete**: When a user unmarks a completed task via the PATCH /complete endpoint

## Access Control

### Task Ownership
- Each task is associated with a single user via the `user_id` field
- Users can only access, modify, or delete tasks they own
- The API layer enforces ownership checks before performing operations on tasks
- Attempts to access tasks owned by other users result in a 403 Forbidden response

## Database Constraints

### Indexes
- Index on `user_id` for efficient querying of user-specific tasks
- Index on `(user_id, completed)` for efficient filtering of completed/incomplete tasks per user

### Foreign Key Constraints
- `user_id` in the Task table references the `id` in the User table
- Cascade deletion disabled to prevent accidental task deletion when a user is removed

## Data Integrity

### Validation at API Layer
- All incoming requests are validated before database operations
- Proper error responses are returned for invalid data
- Required fields are checked before insertion or updates

### Validation at Database Layer
- Database constraints prevent invalid data from being stored
- Unique constraints prevent duplicate entries where appropriate
- Foreign key constraints maintain referential integrity