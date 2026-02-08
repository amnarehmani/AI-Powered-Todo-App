# Quickstart Guide: Authentication & Security Implementation

## Overview
This guide provides instructions for setting up, configuring, and running the authentication and security features for the Todo Full-Stack Web Application.

## Prerequisites
- Node.js 18+ for frontend development
- npm or yarn package manager
- Python 3.11+ for backend development
- pip package manager
- Access to environment configuration

## Frontend Setup (Next.js + Better Auth)

### 1. Install Dependencies
```bash
cd frontend
npm install @better-auth/react @better-auth/node
# or
yarn add @better-auth/react @better-auth/node
```

### 2. Configure Better Auth
Create a configuration file for Better Auth:

```javascript
// frontend/src/lib/auth.js
import { betterAuth } from "@better-auth/node";
import { reactClient } from "@better-auth/react";

export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET,
  database: {
    provider: "sqlite", // or your preferred provider
    url: process.env.DATABASE_URL,
  },
  socialProviders: {
    // Configure social login providers if needed
  },
  emailAndPassword: {
    enabled: true,
    requireEmailVerification: false, // Set to true in production
  },
});

export const client = reactClient({
  baseURL: process.env.NEXT_PUBLIC_BASE_URL || "http://localhost:3000",
  auth,
});
```

### 3. Environment Configuration
Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_BASE_URL=http://localhost:3000
BETTER_AUTH_URL=http://localhost:3000/api/auth
BETTER_AUTH_SECRET=your-super-secret-jwt-signing-key-here
DATABASE_URL=file:./db.sqlite
```

### 4. Implement Authentication Pages
Create authentication pages using Better Auth components:

```jsx
// frontend/src/pages/auth/signin.jsx
import { signIn } from "@better-auth/react";

export default function SignInPage() {
  return (
    <div>
      <h1>Sign In</h1>
      <button onClick={() => signIn("email", { email: "user@example.com", password: "password" })}>
        Sign In
      </button>
    </div>
  );
}
```

## Backend Setup (FastAPI + JWT)

### 1. Install Dependencies
```bash
cd backend
pip install fastapi python-jose[cryptography] passlib[bcrypt] python-multipart
```

### 2. Create JWT Utilities
Create a utility module for JWT operations:

```python
# backend/src/utils/auth_utils.py
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext

SECRET_KEY = "your-secret-key-from-env"  # Use from environment
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            return None
        return user_id
    except JWTError:
        return None
```

### 3. Create Authentication Middleware
Implement middleware to verify JWT tokens:

```python
# backend/src/api/auth_middleware.py
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from src.utils.auth_utils import verify_token

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    user_id = verify_token(token)
    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user_id
```

### 4. Environment Configuration
Create a `.env` file in the backend directory:

```env
BETTER_AUTH_SECRET=your-super-secret-jwt-signing-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
SERVER_HOST=localhost
SERVER_PORT=8000
DATABASE_URL=postgresql://username:password@localhost/dbname
```

## Running the Application

### Development Mode
```bash
# Frontend
cd frontend
npm run dev

# Backend
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### API Endpoint Verification
Once both servers are running, verify the authentication is working:

```bash
# Health check
curl http://localhost:8000/health

# Try to access protected endpoint without token (should return 401)
curl http://localhost:8000/api/protected-endpoint

# Try to access protected endpoint with valid token (should return 200)
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/api/protected-endpoint
```

## Testing the Authentication Flow

### 1. User Registration
```bash
curl -X POST \
     -H "Content-Type: application/json" \
     -d '{"email": "test@example.com", "password": "securePassword123", "first_name": "Test", "last_name": "User"}' \
     http://localhost:3000/api/auth/register
```

### 2. User Login
```bash
curl -X POST \
     -H "Content-Type: application/json" \
     -d '{"email": "test@example.com", "password": "securePassword123"}' \
     http://localhost:3000/api/auth/login
```

### 3. Access Protected Resource
```bash
# Use the token received from login
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/api/users/me/tasks
```

## Configuration Options

### Environment Variables
- `BETTER_AUTH_SECRET`: Secret key for signing JWT tokens
- `JWT_ALGORITHM`: Algorithm used for JWT signing (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes
- `SERVER_HOST`: Host for the server to bind to
- `SERVER_PORT`: Port for the server to listen on
- `DATABASE_URL`: Connection string for the database

## Troubleshooting

### Common Issues

1. **Token Verification Fails**
   - Verify `BETTER_AUTH_SECRET` matches between frontend and backend
   - Check that tokens are properly formatted as "Bearer <token>"
   - Ensure token hasn't expired

2. **Cross-Origin Requests Blocked**
   - Configure CORS settings in both frontend and backend
   - Ensure origins match between frontend and backend configurations

3. **Database Connection Error**
   - Verify `DATABASE_URL` is correctly set
   - Check that the database server is running

### Enable Debug Logging
Set `LOG_LEVEL=debug` in your environment to get more detailed logs.

## Security Best Practices

### Token Storage
- Store JWT tokens in httpOnly cookies when possible
- If storing in memory, ensure they're not persisted across sessions
- Never store tokens in localStorage due to XSS vulnerability

### Password Security
- Use bcrypt for password hashing
- Enforce strong password requirements
- Implement rate limiting for authentication endpoints

### Session Management
- Implement proper token expiration
- Consider implementing refresh tokens for better UX
- Log suspicious authentication activities