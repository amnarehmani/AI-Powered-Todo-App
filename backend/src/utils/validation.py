from pydantic import BaseModel, validator
from typing import Optional
import re


class TaskCreate(BaseModel):
    """Schema for creating a new task with validation."""
    title: str
    description: Optional[str] = None
    completed: bool = False

    @validator('title')
    def title_must_not_be_empty(cls, v):
        if not v or v.strip() == "":
            raise ValueError('Title must not be empty')
        if len(v) > 255:
            raise ValueError('Title must be less than 256 characters')
        return v.strip()

    @validator('description')
    def description_must_not_exceed_limit(cls, v):
        if v and len(v) > 1000:  # Limit description to 1000 characters
            raise ValueError('Description must be less than 1001 characters')
        return v


class TaskUpdate(BaseModel):
    """Schema for updating an existing task with validation."""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

    @validator('title')
    def title_must_not_be_empty(cls, v):
        if v is not None:  # Only validate if the field is provided
            if not v or v.strip() == "":
                raise ValueError('Title must not be empty')
            if len(v) > 255:
                raise ValueError('Title must be less than 256 characters')
            return v.strip()
        return v

    @validator('description')
    def description_must_not_exceed_limit(cls, v):
        if v is not None:  # Only validate if the field is provided
            if len(v) > 1000:  # Limit description to 1000 characters
                raise ValueError('Description must be less than 1001 characters')
        return v


class UserCreate(BaseModel):
    """Schema for creating a new user with validation."""
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    password: str

    @validator('email')
    def email_must_be_valid(cls, v):
        # Basic email validation regex
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, v):
            raise ValueError('Email must be valid')
        if len(v) > 255:
            raise ValueError('Email must be less than 256 characters')
        return v.lower()

    @validator('first_name', 'last_name')
    def name_must_not_exceed_limit(cls, v):
        if v and len(v) > 50:
            raise ValueError('Name must be less than 51 characters')
        return v

    @validator('password')
    def password_must_be_strong(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        # Check for at least one uppercase, lowercase, and digit
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not re.search(r'[a-z]', v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not re.search(r'\d', v):
            raise ValueError('Password must contain at least one digit')
        return v