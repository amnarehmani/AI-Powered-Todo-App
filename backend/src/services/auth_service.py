from typing import Optional
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from uuid import UUID
from datetime import datetime, timedelta
from passlib.context import CryptContext
from jose import jwt
import asyncio

from ..models.user import User, UserCreate
from ..models.refresh_token import RefreshToken
from ..config.settings import settings
from ..utils.exceptions import DatabaseOperationException, DuplicateUserException, InvalidCredentialsException


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    """Service class to handle authentication-related business logic."""

    def __init__(self, session: AsyncSession):
        self.session = session

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a plain password against a hashed password."""
        return pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Generate a hash for the given password."""
        return pwd_context.hash(password)

    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate a user by email and password."""
        try:
            # Find user by email
            statement = select(User).where(User.email == email)
            result = await self.session.exec(statement)
            user = result.first()

            if not user:
                # To prevent timing attacks, we still verify a password even if user doesn't exist
                # This avoids revealing whether an email exists in the system
                self.verify_password(password, "dummy_hash_for_timing_attack_prevention")
                return None

            if not self.verify_password(password, user.hashed_password):
                return None

            return user
        except Exception as e:
            raise DatabaseOperationException(f"Failed to authenticate user: {str(e)}")

    async def create_user(self, user_data: UserCreate) -> User:
        """Create a new user with the given data."""
        try:
            # Check if user with this email already exists
            statement = select(User).where(User.email == user_data.email)
            result = await self.session.exec(statement)
            existing_user = result.first()
            
            if existing_user:
                raise DuplicateUserException(user_data.email)

            # Hash the password
            hashed_password = self.get_password_hash(user_data.password)

            # Create the user object
            user = User(
                email=user_data.email,
                first_name=user_data.first_name,
                last_name=user_data.last_name,
                hashed_password=hashed_password
            )

            # Add to session and commit
            self.session.add(user)
            await self.session.commit()
            await self.session.refresh(user)

            return user
        except DuplicateUserException:
            raise
        except Exception as e:
            raise DatabaseOperationException(f"Failed to create user: {str(e)}")

    def create_access_token(self, user_id: UUID, email: str) -> str:
        """Create a new access token for the given user."""
        try:
            # Prepare the token data
            token_data = {
                "sub": str(user_id),
                "email": email,
                "exp": datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes),
                "iat": datetime.utcnow()
            }

            # Encode the token
            token = jwt.encode(token_data, settings.secret_key, algorithm=settings.algorithm)
            return token
        except Exception as e:
            raise DatabaseOperationException(f"Failed to create access token: {str(e)}")

    async def get_user_by_id(self, user_id: UUID) -> Optional[User]:
        """Retrieve a user by their ID."""
        try:
            statement = select(User).where(User.id == user_id)
            result = await self.session.exec(statement)
            user = result.first()
            return user
        except Exception as e:
            raise DatabaseOperationException(f"Failed to retrieve user: {str(e)}")

    async def create_refresh_token(self, user_id: UUID) -> RefreshToken:
        """Create a new refresh token for the user."""
        try:
            from datetime import datetime, timedelta
            import secrets

            # Generate a random token
            token = secrets.token_urlsafe(32)

            # Set expiration (e.g., 7 days)
            expires_at = datetime.utcnow() + timedelta(days=7)

            # Create refresh token object
            refresh_token = RefreshToken(
                token=token,
                user_id=user_id,
                expires_at=expires_at
            )

            # Add to session and commit
            self.session.add(refresh_token)
            await self.session.commit()
            await self.session.refresh(refresh_token)

            return refresh_token
        except Exception as e:
            raise DatabaseOperationException(f"Failed to create refresh token: {str(e)}")

    async def validate_refresh_token(self, token: str) -> Optional[RefreshToken]:
        """Validate a refresh token and return the token object if valid."""
        try:
            statement = select(RefreshToken).where(
                RefreshToken.token == token,
                RefreshToken.revoked == False,
                RefreshToken.expires_at > datetime.utcnow()
            )
            result = await self.session.exec(statement)
            refresh_token = result.first()
            return refresh_token
        except Exception as e:
            raise DatabaseOperationException(f"Failed to validate refresh token: {str(e)}")

    async def revoke_refresh_token(self, token: str) -> bool:
        """Revoke a refresh token."""
        try:
            refresh_token = await self.validate_refresh_token(token)
            if not refresh_token:
                return False

            refresh_token.revoked = True
            self.session.add(refresh_token)
            await self.session.commit()
            return True
        except Exception as e:
            raise DatabaseOperationException(f"Failed to revoke refresh token: {str(e)}")