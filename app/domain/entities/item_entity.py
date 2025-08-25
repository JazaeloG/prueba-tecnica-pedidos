from dataclasses import dataclass
from typing import Optional
from decimal import Decimal, ROUND_HALF_UP

@dataclass
class Item:
    """
    Representa un ítem en una orden.
    
    Attributes:
        id (Optional[int]): ID del ítem
        name (str): Nombre del ítem
        price (float): Precio del ítem, debe ser mayor que 0
    
    Methods:
        validate(): Valida los atributos del ítem"""
    id: Optional[int] = None
    name: str = ""
    price: float = 0.0
    
    def __post_init__(self):
        if self.price != 0.0:
            self.price = float(Decimal(self.price).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    
    def validate(self):
        if not self.name.strip():
            raise ValueError("Item name is required")
        
        if self.price <= 0:
            raise ValueError("Item price must be greater than 0")