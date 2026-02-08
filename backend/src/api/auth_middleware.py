from fastapi import HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Optional
from uuid import UUID

from ..config.settings import settings


security = HTTPBearer()


def verify_token(token: str) -> Optional[dict]:
    """
    Verify the JWT token and return the payload if valid.
    """
    try:
        payload = jwt.decode(
            token, 
            settings.secret_key, 
            algorithms=[settings.algorithm]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        # Convert user_id to UUID if it's valid
        try:
            UUID(user_id)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid user ID in token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def auth_middleware(request: Request, call_next):
    """
    Middleware to verify JWT tokens for protected endpoints.
    """
    # Define paths that don't require authentication
    public_paths = ["/docs", "/redoc", "/openapi.json", "/health", "/auth/register", "/auth/login", "/auth/refresh", "/auth/logout"]

    if request.url.path in public_paths or request.method == "OPTIONS":
        response = await call_next(request)
        return response

    # For protected routes (API routes and user routes), check for authentication
    # Exclude auth routes which handle authentication themselves
    protected_paths = ["/api/", "/users/"]
    auth_related_paths = ["/auth/"]
    
    is_protected = any(request.url.path.startswith(path) for path in protected_paths)
    is_auth_route = any(request.url.path.startswith(path) for path in auth_related_paths)
    
    if is_protected and not is_auth_route:
        # Check for Authorization header
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization header is missing",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Verify the token
        token_parts = auth_header.split()
        if len(token_parts) != 2 or token_parts[0].lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authorization header format",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token = token_parts[1]
        payload = verify_token(token)

        # Add user info to request state for use in endpoints
        request.state.user_id = payload.get("sub")
        request.state.user_email = payload.get("email")

    response = await call_next(request)
    return response