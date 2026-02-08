# Todo Full-Stack Web Application

This is a full-stack todo application with frontend, backend, authentication, database persistence, and deployment readiness.

## Project Structure

```
backend/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── task.py          # Task model definition with SQLModel
│   │   └── user.py          # User model definition with SQLModel
│   ├── services/
│   │   ├── __init__.py
│   │   ├── task_service.py  # Business logic for task operations
│   │   └── database_service.py # Database connection and session management
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # Dependency injection utilities
│   │   ├── auth_middleware.py # JWT authentication middleware
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── tasks.py     # Task-related endpoints
│   │       └── auth.py      # Authentication endpoints
│   ├── config/
│   │   ├── __init__.py
│   │   ├── database.py      # Database connection setup
│   │   └── settings.py      # Configuration settings
│   └── main.py              # Application entry point
├── migrations/              # Database migration scripts
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 001_initial_schema.py
├── alembic.ini              # Alembic configuration for migrations
├── requirements.txt         # Python dependencies
├── requirements-dev.txt     # Development dependencies
├── .env.example            # Environment variables example
└── .env                    # Environment variables (gitignored)

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   ├── services/
│   │   ├── apiClient.js    # API client with JWT handling
│   │   └── authService.js  # Authentication service
│   ├── utils/
│   └── hooks/
├── package.json
├── .env.example
└── .env                   # Environment variables (gitignored)

tests/
├── __init__.py
├── conftest.py             # Test configuration
├── unit/
│   ├── __init__.py
│   ├── test_task_model.py
│   └── test_task_service.py
├── integration/
│   ├── __init__.py
│   ├── test_task_endpoints.py
│   └── test_auth_middleware.py
└── contract/
    ├── __init__.py
    └── test_api_contracts.py

docker-compose.yml           # Docker configuration for local deployment
Dockerfile                  # Backend Dockerfile
README.md                   # Project documentation
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # For development/testing
   ```

4. Copy the environment example and configure your settings:
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` with your specific configuration.

5. Run the application:
   ```bash
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Copy the environment example and configure your settings:
   ```bash
   cp .env.example .env.local
   ```
   Then edit `.env.local` with your specific configuration.

4. Run the development server:
   ```bash
   npm run dev
   ```

## API Documentation

The backend API documentation is available at `http://localhost:8000/docs` when the server is running.

## Testing

To run backend tests:
```bash
cd backend
pytest
```

To run frontend tests:
```bash
cd frontend
npm test
```

## Deployment

For deployment instructions, see the quickstart guide in the specs directory.