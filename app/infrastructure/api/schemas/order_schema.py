from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import List
from .response import BaseResponse

class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    price: float = Field(..., gt=0, description="Item price must be greater than 0")

    @field_validator('name')
    @classmethod
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Item name cannot be empty')
        return v.strip()

class OrderCreate(BaseModel):
    customer_name: str = Field(..., min_length=1, max_length=100, description="Customer name")
    items: List[ItemCreate] = Field(..., min_items=1, description="List of order items")

    @field_validator('customer_name')
    @classmethod
    def customer_name_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Customer name cannot be empty')
        return v.strip()

    @field_validator('items')
    @classmethod
    def items_not_empty(cls, v):
        if not v:
            raise ValueError('Order must have at least one item')
        return v

class ItemResponse(BaseModel):
    id: int
    name: str
    price: float

class OrderResponse(BaseModel):
    id: int
    customer_name: str
    created_at: datetime
    items: List[ItemResponse]
    total_amount: float

    class Config:
        from_attributes = True

class OrderListResponse(BaseResponse):
    data: List[OrderResponse]

class OrderDetailResponse(BaseResponse):
    data: OrderResponse

class OrderPaginatedResponse(BaseResponse):
    data: dict