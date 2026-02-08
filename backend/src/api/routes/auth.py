from fastapi import APIRouter, Depends, HTTPException, status, Request
from uuid import UUID
from datetime import datetime, timedelta
from jose import jwt

from ...models.user import User, UserBase, UserCreate
from ...services.auth_service import AuthService
from ...services.database_service import get_db_session
from fastapi import Depends
from ...config.settings import settings
from ...utils.exceptions import UnauthorizedAccessException, DatabaseOperationException, DuplicateUserException, InvalidCredentialsException
from sqlmodel.ext.asyncio.session import AsyncSession
from pydantic import BaseModel


router = APIRouter(prefix="/auth", tags=["auth"])


class UserRegisterRequest(BaseModel):
    email: str
    password: str
    first_name: str = None
    last_name: str = None


class UserLoginRequest(BaseModel):
    email: str
    password: str


class TokenRefreshRequest(BaseModel):
    refresh_token: str


class TokenLogoutRequest(BaseModel):
    refresh_token: str


def create_access_token(data: dict, expires_delta: timedelta = None):
    """Create a new access token with the given data and expiration."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(
    request: Request,
    user_data: UserRegisterRequest,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Register a new user and return JWT tokens."""
    try:
        # Create UserCreate object from request data
        user_create = UserCreate(
            email=user_data.email,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            password=user_data.password
        )

        # Create auth service instance
        auth_service = AuthService(db_session)

        # Create the user
        user = await auth_service.create_user(user_create)

        # Create access token
        access_token = auth_service.create_access_token(user.id, user.email)

        # Create refresh token
        refresh_token = await auth_service.create_refresh_token(user.id)

        return {
            "success": True,
            "data": {
                "user": {
                    "id": str(user.id),
                    "email": user.email,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "created_at": user.created_at.isoformat()
                },
                "token": access_token,
                "refresh_token": refresh_token.token
            },
            "message": "Registration successful"
        }
    except DatabaseOperationException as e:
        raise e
    except DuplicateUserException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "success": False,
                "error": {
                    "code": "SERVER_001",
                    "message": f"Registration failed: {str(e)}"
                }
            }
        )


@router.post("/login")
async def login_user(
    request: Request,
    login_data: UserLoginRequest,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Authenticate user and return JWT tokens."""
    try:
        # Create auth service instance
        auth_service = AuthService(db_session)

        # Authenticate the user
        user = await auth_service.authenticate_user(login_data.email, login_data.password)

        if not user:
            raise InvalidCredentialsException()

        # Create access token
        access_token = auth_service.create_access_token(user.id, user.email)

        # Create refresh token
        refresh_token = await auth_service.create_refresh_token(user.id)

        return {
            "success": True,
            "data": {
                "user": {
                    "id": str(user.id),
                    "email": user.email,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                },
                "token": access_token,
                "refresh_token": refresh_token.token
            },
            "message": "Login successful"
        }
    except DatabaseOperationException as e:
        raise e
    except InvalidCredentialsException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "success": False,
                "error": {
                    "code": "SERVER_001",
                    "message": f"Login failed: {str(e)}"
                }
            }
        )


@router.post("/logout")
async def logout_user(
    logout_data: TokenLogoutRequest,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Invalidate user session by revoking refresh token."""
    # In a stateless JWT system, we can't invalidate the access token directly
    # But we can revoke the refresh token to prevent future token refreshes
    try:
        # Create auth service instance
        auth_service = AuthService(db_session)

        # Revoke the refresh token
        success = auth_service.revoke_refresh_token(logout_data.refresh_token)

        if not success:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid refresh token"
            )

        return {
            "success": True,
            "message": "Logout successful"
        }
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Logout failed: {str(e)}"
        )


@router.post("/refresh")
async def refresh_token(
    refresh_data: TokenRefreshRequest,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Refresh an expired JWT token."""
    try:
        # Create auth service instance
        auth_service = AuthService(db_session)

        # Validate the refresh token
        refresh_token_obj = auth_service.validate_refresh_token(refresh_data.refresh_token)

        if not refresh_token_obj:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired refresh token",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Get the user associated with the refresh token
        user = auth_service.get_user_by_id(refresh_token_obj.user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User associated with refresh token not found",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create new access token
        new_access_token = auth_service.create_access_token(user.id, user.email)

        # Optionally create a new refresh token (refresh token rotation)
        new_refresh_token = auth_service.create_refresh_token(user.id)

        # Revoke the old refresh token (optional security measure)
        auth_service.revoke_refresh_token(refresh_data.refresh_token)

        return {
            "success": True,
            "data": {
                "token": new_access_token,
                "refresh_token": new_refresh_token.token
            },
            "message": "Token refreshed successfully"
        }
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not refresh token"
        )


@router.get("/profile")
async def get_profile(
    request: Request,
    db_session: AsyncSession = Depends(get_db_session)
):
    """Retrieve authenticated user's profile information."""
    # The user ID should be available in request.state from the auth middleware
    user_id_str = getattr(request.state, 'user_id', None)
    user_email = getattr(request.state, 'user_email', None)

    if not user_id_str:
        raise UnauthorizedAccessException()

    try:
        # Convert user_id to UUID
        user_id = UUID(user_id_str)

        # Create auth service instance
        auth_service = AuthService(db_session)

        # Fetch the user from the database
        user = auth_service.get_user_by_id(user_id)

        if not user:
            raise UnauthorizedAccessException()

        return {
            "success": True,
            "data": {
                "user": {
                    "id": str(user.id),
                    "email": user.email,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "created_at": user.created_at.isoformat(),
                    "last_login_at": datetime.utcnow().isoformat()
                }
            }
        }
    except ValueError:
        # Invalid UUID format
        raise UnauthorizedAccessException()
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail=str(e))