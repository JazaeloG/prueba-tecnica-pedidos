from pydantic import BaseModel, Field
from typing import Generic, TypeVar, List

T = TypeVar('T')

class PaginationParams(BaseModel):
    page: int = Field(1, ge=1, description="Page number")
    size: int = Field(10, ge=1, le=100, description="Items per page")

class PaginatedResponse(BaseModel, Generic[T]):
    data: List[T]
    total: int
    page: int
    size: int
    total_pages: int
    has_next: bool
    has_prev: bool

    @classmethod
    def create(
        cls, 
        data: List[T], 
        total: int, 
        pagination: PaginationParams
    ) -> 'PaginatedResponse[T]':
        total_pages = (total + pagination.size - 1) // pagination.size
        has_next = pagination.page < total_pages
        has_prev = pagination.page > 1

        return cls(
            data=data,
            total=total,
            page=pagination.page,
            size=pagination.size,
            total_pages=total_pages,
            has_next=has_next,
            has_prev=has_prev
        )