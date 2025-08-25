from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.errors import handle_app_error
from app.application.use_cases.order_use_case import OrderUseCases
from app.infrastructure.database.repositories.sql_order_repository import SQLOrderRepository
from app.infrastructure.api.schemas.order_schema import (
    OrderCreate,
    OrderDetailResponse, OrderPaginatedResponse
)
from app.infrastructure.api.schemas.pagination import PaginationParams, PaginatedResponse
from app.infrastructure.api.schemas.response import success_response

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=OrderDetailResponse, status_code=201)
def create_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    try:
        repository = SQLOrderRepository(db)
        use_case = OrderUseCases(repository)
        
        order = use_case.create_order(
            customer_name=order_data.customer_name,
            items_data=[item.model_dump() for item in order_data.items]
        )
        
        return success_response(data=order, message="Order created successfully")
        
    except Exception as e:
        handle_app_error(e)

@router.get("/", response_model=OrderPaginatedResponse)
def list_orders(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db)
):
    try:
        repository = SQLOrderRepository(db)
        use_case = OrderUseCases(repository)
        
        pagination = PaginationParams(page=page, size=size)
        orders, total_count = use_case.get_orders_paginated(pagination)
        
        paginated_data = PaginatedResponse.create(orders, total_count, pagination)
        
        return success_response(
            data=paginated_data.model_dump(),
            message="Orders retrieved successfully"
        )
        
    except Exception as e:
        handle_app_error(e)

@router.get("/{order_id}", response_model=OrderDetailResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    try:
        repository = SQLOrderRepository(db)
        use_case = OrderUseCases(repository)
        
        order = use_case.get_order(order_id)
        return success_response(data=order, message="Order retrieved successfully")
        
    except Exception as e:
        handle_app_error(e)

@router.delete("/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):
    try:
        repository = SQLOrderRepository(db)
        use_case = OrderUseCases(repository)
        
        use_case.delete_order(order_id)
        return success_response(message="Order deleted successfully")
        
    except Exception as e:
        handle_app_error(e)