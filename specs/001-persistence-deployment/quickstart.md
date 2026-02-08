# Quickstart Guide: Persistence, Data Integrity & Deployment

## Overview
This guide provides instructions for setting up, configuring, and deploying the Todo application with persistent storage using Neon Serverless PostgreSQL and SQLModel ORM.

## Prerequisites
- Python 3.11 or higher
- Node.js 18+ for frontend development
- pip package manager
- Access to Neon Serverless PostgreSQL instance
- Environment for managing secrets (environment variables)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd todo-application
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # For development/testing
```

### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install
```

### 4. Environment Configuration
Create a `.env` file in the backend directory with the following variables:

```env
DATABASE_URL=postgresql://username:password@ep-name.region.aws.neon.tech/dbname
BETTER_AUTH_SECRET=your-super-secret-jwt-signing-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
SERVER_HOST=localhost
SERVER_PORT=8000
ENVIRONMENT=development  # or production
LOG_LEVEL=info
```

Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000/api/auth
```

### 5. Database Setup
Run the database migrations to create the required tables:

```bash
# Using alembic for migrations
alembic upgrade head
```

Alternatively, if using SQLModel's migration capabilities:

```bash
python -m src.database.create_tables
```

## Running the Application

### Development Mode
```bash
# Terminal 1: Start the backend
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Start the frontend
cd frontend
npm run dev
```

### Production Mode
```bash
# Backend
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4

# Frontend
npm run build
npm run start
```

## Testing the API

### Running Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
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

## Deployment

### Docker (Recommended)
```dockerfile
# Backend Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```dockerfile
# Frontend Dockerfile
FROM node:18-alpine

WORKDIR /app

COPY frontend/package*.json ./
RUN npm ci --only=production

COPY frontend/ .

EXPOSE 3000

CMD ["npm", "run", "start"]
```

Build and run:
```bash
# Build backend
docker build -f backend/Dockerfile -t todo-backend .

# Build frontend
docker build -f frontend/Dockerfile -t todo-frontend .

# Run with docker-compose
docker-compose up
```

### Environment-Specific Deployments
For different environments, adjust the following:

#### Development
- Use local database or development Neon instance
- Enable debug logging
- Allow CORS for frontend development server

#### Staging
- Use staging Neon instance
- Moderate logging levels
- Test data isolation

#### Production
- Use production Neon instance
- Minimal logging (security consideration)
- Optimized connection pooling
- SSL/TLS enforced

## Data Integrity & Persistence

### Migration Management
To create a new migration after making model changes:

```bash
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

### Data Validation
The application enforces data integrity through:
- Database-level constraints (foreign keys, not null, etc.)
- Application-level validation in service layer
- Request validation using Pydantic models
- Proper error handling and transaction management

### Task Ownership Enforcement
- All task queries are filtered by authenticated user ID
- API endpoints validate that users can only access their own tasks
- Database foreign key constraints prevent cross-user data access
- Middleware enforces authentication for all protected endpoints

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify `DATABASE_URL` is correctly set
   - Check that the Neon Serverless PostgreSQL instance is active
   - Ensure firewall rules allow connections

2. **Environment Variables Not Loading**
   - Verify .env files are in the correct directories
   - Check that environment variables are properly formatted
   - Ensure the application has permission to read the files

3. **Migration Failures**
   - Check that the database is accessible
   - Verify migration files are correctly formatted
   - Look for conflicts in migration history

### Enable Debug Logging
Set `LOG_LEVEL=debug` in your environment to get more detailed logs.

## Security Considerations

### Data Isolation
- User data is isolated through foreign key relationships
- All queries are filtered by user ID
- Access controls are enforced at both database and application levels

### Connection Security
- SSL/TLS encryption for database connections
- Secure handling of database credentials
- Connection pooling for efficiency and security
- Regular rotation of database credentials