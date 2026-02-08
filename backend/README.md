# Todo API Backend

This is a FastAPI-based backend for a todo application with JWT authentication and PostgreSQL database integration.

## Features

- Secure JWT-based authentication
- Full CRUD operations for tasks
- User-specific task access
- PostgreSQL database with SQLModel ORM
- Alembic for database migrations
- Comprehensive error handling
- Unit tests for all endpoints

## Prerequisites

- Python 3.9+
- PostgreSQL database (we recommend Neon Serverless)
- pip package manager

## Setup

1. Clone the repository
2. Navigate to the backend directory
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
6. Update the `.env` file with your database credentials and JWT secret
7. Run database migrations:
   ```bash
   alembic upgrade head
   ```
8. Start the development server:
   ```bash
   uvicorn src.main:app --reload
   ```

## Environment Variables

The following environment variables need to be set:

- `DATABASE_URL`: PostgreSQL connection string for Neon Serverless
- `BETTER_AUTH_SECRET`: Secret key for JWT signing
- `JWT_ALGORITHM`: Algorithm used for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time (default: 30)
- `SERVER_HOST`: Host for the server (default: localhost)
- `SERVER_PORT`: Port for the server (default: 8000)
- `ENVIRONMENT`: Environment type (development/production)
- `LOG_LEVEL`: Logging level (default: info)

## API Documentation

API documentation is available at:
- Interactive docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

Detailed API documentation is available in [API_DOCUMENTATION.md](API_DOCUMENTATION.md).

## Authentication API Endpoints

The application provides the following authentication endpoints:

### Registration
- **Endpoint**: `POST /auth/register`
- **Description**: Register a new user account
- **Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "first_name": "John",
  "last_name": "Doe"
}
```
- **Response**: User object with access and refresh tokens

### Login
- **Endpoint**: `POST /auth/login`
- **Description**: Authenticate user and return JWT tokens
- **Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```
- **Response**: User object with access and refresh tokens

### Logout
- **Endpoint**: `POST /auth/logout`
- **Description**: Revoke refresh token to invalidate session
- **Request Body**:
```json
{
  "refresh_token": "refresh-token-string"
}
```

### Token Refresh
- **Endpoint**: `POST /auth/refresh`
- **Description**: Refresh expired access token
- **Request Body**:
```json
{
  "refresh_token": "refresh-token-string"
}
```

### Get Profile
- **Endpoint**: `GET /auth/profile`
- **Description**: Retrieve authenticated user's profile information
- **Requires**: Valid access token in Authorization header

## Running Tests

To run the unit tests:
```bash
pytest
```

To run tests with coverage:
```bash
pytest --cov=src
```

## Project Structure

```
backend/
├── src/                    # Main application source code
│   ├── api/               # API routes and middleware
│   ├── config/            # Configuration settings
│   ├── models/            # Database models
│   ├── services/          # Business logic services
│   ├── utils/             # Utility functions
│   ├── main.py           # Main application entry point
├── migrations/            # Database migration files
├── tests/                 # Test files
├── alembic.ini           # Alembic configuration
├── requirements.txt      # Production dependencies
├── requirements-dev.txt  # Development dependencies
├── .env.example         # Example environment variables
└── API_DOCUMENTATION.md # API documentation
```

## Database Migrations

To create a new migration:
```bash
alembic revision --autogenerate -m "Description of changes"
```

To apply migrations:
```bash
alembic upgrade head
```

To downgrade:
```bash
alembic downgrade -1
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for your changes
5. Run the tests (`pytest`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a pull request