# Data Model: Authentication & Security

## Overview
This document defines the data model for the authentication and security implementation, including entity definitions, relationships, validation rules, and state transitions.

## Entities

### User Entity
Represents an authenticated user identified by unique credentials and associated with a security token.

**Fields:**
- `id` (UUID/String): Unique identifier for the user (primary key)
- `email` (String): User's email address (unique, required)
- `password_hash` (String): Hashed password for authentication
- `first_name` (String, optional): User's first name
- `last_name` (String, optional): User's last name
- `is_active` (Boolean): Account status (default: true)
- `created_at` (DateTime): Timestamp of account creation
- `updated_at` (DateTime): Timestamp of last update
- `last_login_at` (DateTime, optional): Timestamp of last login

**Validation Rules:**
- Email must be a valid email format
- Email must be unique across all users
- Password must meet security requirements (length, complexity)
- First and last names must not exceed 50 characters each

**Relationships:**
- Has many Tasks (one-to-many relationship)

### Security Token Entity
Represents an encrypted credential that authenticates the user's session and contains user identification information.

**Fields:**
- `id` (UUID): Unique identifier for the token (primary key)
- `user_id` (UUID/String): Foreign key referencing the user (required)
- `token_type` (String): Type of token (e.g., "access", "refresh") (required)
- `token_value` (String): The actual token value (encrypted, required)
- `expires_at` (DateTime): Expiration timestamp (required)
- `issued_at` (DateTime): Issue timestamp (required)
- `is_revoked` (Boolean): Revocation status (default: false)
- `device_info` (String, optional): Information about the device where token is used

**Validation Rules:**
- Token value must be encrypted before storage
- Expiration time must be in the future
- Token type must be one of the allowed values
- Cannot be revoked if already expired

**Relationships:**
- Belongs to one User (many-to-one relationship)

### Task Entity (Referenced for Isolation)
Represents a user's personal data that should only be accessible to the owning user.

**Fields:**
- `id` (UUID): Unique identifier for the task (primary key)
- `title` (String): Title of the task (required)
- `description` (Text, optional): Detailed description of the task
- `completed` (Boolean): Flag indicating whether the task is completed (default: false)
- `user_id` (UUID/String): Foreign key linking to the user who owns the task (required)
- `created_at` (DateTime): Timestamp of creation
- `updated_at` (DateTime): Timestamp of last update

**Validation Rules:**
- Title must not be empty
- User ID must correspond to an existing user
- Completed flag must be a boolean value

**Relationships:**
- Belongs to one User (many-to-one relationship)

## State Transitions

### User State Transitions
- **Inactive → Active**: When user confirms their account or admin activates it
- **Active → Inactive**: When account is deactivated by user or admin

### Security Token State Transitions
- **Valid → Expired**: When the current time exceeds the token's expiration time
- **Valid → Revoked**: When the token is manually revoked (e.g., user logout, security concern)

## Access Control

### User Isolation
- Each task is associated with a single user via the `user_id` field
- Users can only access, modify, or delete tasks they own
- The API layer enforces ownership checks before performing operations on tasks
- Attempts to access tasks owned by other users result in a 403 Forbidden response

## Database Constraints

### Indexes
- Index on `email` for efficient user lookup
- Index on `user_id` in Task table for efficient querying of user-specific tasks
- Index on `user_id` and `token_type` in Security Token table for efficient token management

### Foreign Key Constraints
- `user_id` in the Task table references the `id` in the User table
- `user_id` in the Security Token table references the `id` in the User table
- Cascade deletion disabled to prevent accidental data loss

## Data Integrity

### Validation at API Layer
- All incoming requests are validated before database operations
- Proper error responses are returned for invalid data
- Required fields are checked before insertion or updates

### Validation at Database Layer
- Database constraints prevent invalid data from being stored
- Unique constraints prevent duplicate entries where appropriate
- Foreign key constraints maintain referential integrity