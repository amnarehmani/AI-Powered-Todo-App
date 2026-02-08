from fastapi import HTTPException, status


class TaskNotFoundException(HTTPException):
    def __init__(self, task_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "success": False,
                "error": {
                    "code": "TASK_001",
                    "message": f"Task with id {task_id} not found",
                    "details": {"task_id": task_id}
                }
            }
        )


class UserNotFoundException(HTTPException):
    def __init__(self, user_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "success": False,
                "error": {
                    "code": "USER_001",
                    "message": f"User with id {user_id} not found",
                    "details": {"user_id": user_id}
                }
            }
        )


class UnauthorizedAccessException(HTTPException):
    def __init__(self, message: str = "Not authorized to access this resource"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "success": False,
                "error": {
                    "code": "AUTH_002",
                    "message": message
                }
            }
        )


class DatabaseOperationException(HTTPException):
    def __init__(self, operation: str):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "success": False,
                "error": {
                    "code": "SERVER_001",
                    "message": f"Database operation failed: {operation}",
                    "details": {"operation": operation}
                }
            }
        )


class ValidationErrorException(HTTPException):
    def __init__(self, message: str, code: str = "VALIDATION_001"):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "success": False,
                "error": {
                    "code": code,
                    "message": message
                }
            }
        )


class InvalidCredentialsException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": {
                    "code": "AUTH_004",
                    "message": "Invalid credentials"
                }
            },
            headers={"WWW-Authenticate": "Bearer"}
        )


class DuplicateUserException(HTTPException):
    def __init__(self, email: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "success": False,
                "error": {
                    "code": "AUTH_003",
                    "message": f"User with email {email} already exists"
                }
            }
        )