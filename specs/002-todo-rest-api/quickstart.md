# Quickstart Guide: Todo REST API Backend

## Overview
This guide provides instructions for setting up, configuring, and running the Todo REST API Backend.

## Prerequisites
- Python 3.11 or higher
- pip package manager
- Access to Neon Serverless PostgreSQL database
- Environment for managing secrets (environment variables)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # For development/testing
```

### 4. Environment Configuration
Create a `.env` file in the project root with the following variables:

```env
DATABASE_URL=postgresql://username:password@neon-host.region.neon.tech/dbname
BETTER_AUTH_SECRET=your-super-secret-jwt-signing-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
SERVER_HOST=localhost
SERVER_PORT=8000
ENVIRONMENT=development  # or production
LOG_LEVEL=info
```

### 5. Database Setup
Run the database migrations to create the required tables:

```bash
# Using alembic for migrations
alembic upgrade head
```

Alternatively, if using SQLModel's migration capabilities:

```bash
python -m src.models.create_tables
```

## Running the Application

### Development Mode
```bash
# Using uvicorn directly
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Or using the run script if available
python -m src.main
```

### Production Mode
```bash
# Using uvicorn with production settings
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Testing the API

### Running Tests
```bash
# Run all tests
pytest

# Run unit tests only
pytest tests/unit/

# Run integration tests only
pytest tests/integration/

# Run with coverage
pytest --cov=src
```

### API Endpoint Verification
Once the server is running, verify the API is working:

```bash
# Health check
curl http://localhost:8000/health

# Get API documentation
curl http://localhost:8000/docs  # Swagger UI
curl http://localhost:8000/openapi.json  # OpenAPI spec
```

## API Usage Example

### 1. Get User's Tasks
```bash
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/api/v1/users/user-id-here/tasks
```

### 2. Create a Task
```bash
curl -X POST \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"title": "New Task", "description": "Task description", "completed": false}' \
     http://localhost:8000/api/v1/users/user-id-here/tasks
```

## Configuration Options

### Environment Variables
- `DATABASE_URL`: Connection string for the PostgreSQL database
- `BETTER_AUTH_SECRET`: Secret key for signing JWT tokens
- `JWT_ALGORITHM`: Algorithm used for JWT signing (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes
- `SERVER_HOST`: Host for the server to bind to
- `SERVER_PORT`: Port for the server to listen on
- `ENVIRONMENT`: Current environment (development/production)
- `LOG_LEVEL`: Logging level (debug/info/warning/error)

### Database Migrations
To create a new migration after making model changes:

```bash
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify `DATABASE_URL` is correctly set
   - Check that the Neon Serverless PostgreSQL instance is active
   - Ensure firewall rules allow connections

2. **JWT Authentication Fails**
   - Verify `BETTER_AUTH_SECRET` matches the one used to generate the token
   - Check that the token hasn't expired
   - Ensure the token format is "Bearer <token>"

3. **Port Already in Use**
   - Change the `SERVER_PORT` environment variable
   - Kill any existing processes using the port

### Enable Debug Logging
Set `LOG_LEVEL=debug` in your environment to get more detailed logs.

## Deployment

### Docker (Recommended)
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t todo-backend .
docker run -p 8000:8000 -e DATABASE_URL=... -e BETTER_AUTH_SECRET=... todo-backend
```

### Cloud Platforms
The application can be deployed to platforms like:
- AWS (using ECS, Lambda, or Elastic Beanstalk)
- Google Cloud Platform (using Cloud Run or App Engine)
- Azure (using Container Instances or App Service)
- Heroku
- Railway
- Fly.io

For all platforms, ensure environment variables are properly configured.