from pydantic import BaseModel
from typing import TypeVar, Generic, Any

T = TypeVar("T")

class StandardResponse(BaseModel, Generic[T]):
    statusCode: int 
    error: str | list[dict[str, Any]] | None
    message: str 
    data: T