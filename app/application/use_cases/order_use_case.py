from typing import List, Optional, Tuple
from decimal import Decimal, ROUND_HALF_UP
from app.domain.entities.order_entity import Order
from app.domain.entities.item_entity import Item
from app.domain.repositories.order_repository import OrderRepository
from app.core.errors import ValidationError, NotFoundError
from app.infrastructure.api.schemas.pagination import PaginationParams

class OrderUseCases:
    
    def __init__(self, order_repository: OrderRepository):
        self.order_repository = order_repository
    
    def create_order(self, customer_name: str, items_data: list) -> Order:

        try:
            order = Order(customer_name=customer_name)
            
            for item_data in items_data:
                rounded_price = float(Decimal(item_data["price"]).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
                
                item = Item(
                    name=item_data["name"].strip(),
                    price=rounded_price
                )
                item.validate()
                order.add_item(item)
            
            order.validate()
            
            return self.order_repository.create(order)
            
        except ValueError as e:
            raise ValidationError(str(e))
    
    def get_order(self, order_id: int) -> Optional[Order]:
        order = self.order_repository.get_by_id(order_id)
        if not order:
            raise NotFoundError(f"Order with ID {order_id} not found")
        return order
    
    def get_all_orders(self, skip: int = 0, limit: int = 100) -> List[Order]:
        return self.order_repository.get_all(skip, limit)
    
    def get_orders_paginated(self, pagination: PaginationParams) -> Tuple[List[Order], int]:
        skip = (pagination.page - 1) * pagination.size
        return self.order_repository.get_all_paginated(skip, pagination.size)
    
    def delete_order(self, order_id: int) -> bool:
        success = self.order_repository.delete(order_id)
        if not success:
            raise NotFoundError(f"Order with ID {order_id} not found")
        return True
    
    def get_total_orders_count(self) -> int:
        return self.order_repository.get_total_count()