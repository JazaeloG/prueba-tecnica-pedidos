from pydantic import BaseModel
from typing import Optional, Any

class BaseResponse(BaseModel):
    success: bool
    message: Optional[str] = None
    data: Optional[Any] = None

class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    details: Optional[dict] = None

def success_response(data: Any = None, message: str = "Operation successful") -> BaseResponse:
    return BaseResponse(success=True, message=message, data=data)

def error_response(error: str, details: Optional[dict] = None) -> ErrorResponse:
    return ErrorResponse(error=error, details=details)