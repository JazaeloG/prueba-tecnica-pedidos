from datetime import datetime
from typing import List, Optional
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
from app.domain.entities.item_entity import Item

@dataclass
class Order:

    """
    Representa una orden de compra.

    Attributes:
        id (Optional[int]): ID de la orden
        customer_name (str): Nombre del cliente
        created_at (datetime): Fecha de creación de la orden
        items (List[Item]): Lista de ítems en la orden
        total_amount (float): Monto total de la orden, calculado automáticamente
    Methods:
        add_item(item: Item): Agrega un ítem a la orden y recalcula el
        total_amount
        validate(): Valida los atributos de la orden
    """
    id: Optional[int] = None
    customer_name: str = ""
    created_at: datetime = None
    items: List[Item] = field(default_factory=list)
    total_amount: float = 0.0
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
    
    def add_item(self, item: Item):
        if item.price <= 0:
            raise ValueError("Item price must be greater than 0")
        self.items.append(item)
        self._calculate_total()
    
    def validate(self):
        if not self.customer_name.strip():
            raise ValueError("Customer name is required")
        
        if not self.items:
            raise ValueError("Order must have at least one item")
        
        for item in self.items:
            item.validate()
    
    def _calculate_total(self):
        total = sum(item.price for item in self.items)
        self.total_amount = float(Decimal(total).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))