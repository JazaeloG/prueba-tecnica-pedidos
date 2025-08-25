import logging
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from decimal import Decimal, ROUND_HALF_UP
from app.domain.entities.order_entity import Order
from app.domain.entities.item_entity import Item
from app.domain.repositories.order_repository import OrderRepository
from app.infrastructure.database.models import OrderModel, ItemModel

logger = logging.getLogger(__name__)

class SQLOrderRepository(OrderRepository):
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, order_id: int) -> Optional[Order]:
        """Obtiene una orden por su ID.
        
        Args:
            order_id: ID de la orden a buscar
            
        Returns:
            Order si existe, None si no se encuentra
        """
        try:
            order_model = self.db.query(OrderModel).filter(OrderModel.id == order_id).first()
            if not order_model:
                logger.warning(f"Orden con ID {order_id} no encontrada")
                return None
            
            return self._to_entity(order_model)
            
        except SQLAlchemyError as e:
            logger.error(f"Error al obtener orden {order_id}: {e}")
            raise
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Order]:
        try:
            order_models = self.db.query(OrderModel).offset(skip).limit(limit).all()
            return [self._to_entity(model) for model in order_models]
        except SQLAlchemyError as e:
            logger.error(f"Error al obtener todas las órdenes: {e}")
            raise
    
    def get_all_paginated(self, skip: int, limit: int) -> Tuple[List[Order], int]:
        order_models = self.db.query(OrderModel).offset(skip).limit(limit).all()
        total_count = self.db.query(func.count(OrderModel.id)).scalar()
        
        orders = [self._to_entity(model) for model in order_models]
        return orders, total_count
    
    def get_total_count(self) -> int:
        return self.db.query(func.count(OrderModel.id)).scalar()
    
    def create(self, order: Order) -> Order:
        """Crea una nueva orden en la base de datos.
        
        Args:
            order: Entidad Order a persistir
            
        Returns:
            Order creada con ID asignado
            
        Raises:
            IntegrityError: Si hay violación de constraints de BD
            SQLAlchemyError: Para otros errores de base de datos
        """
        try:
            order_model = OrderModel(
                customer_name=order.customer_name,
                created_at=order.created_at
            )
            self.db.add(order_model)
            self.db.flush()
            
            for item in order.items:
                rounded_price = float(Decimal(item.price).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
                
                item_model = ItemModel(
                    name=item.name.strip(),
                    price=rounded_price,
                    order_id=order_model.id
                )
                self.db.add(item_model)
            
            self.db.commit()
            self.db.refresh(order_model)
            logger.info(f"Orden {order_model.id} creada exitosamente")
            return self._to_entity(order_model)
            
        except IntegrityError as e:
            self.db.rollback()
            logger.error(f"Error de integridad al crear orden: {e}")
            raise
        except SQLAlchemyError as e:
            self.db.rollback()
            logger.error(f"Error de base de datos al crear orden: {e}")
            raise
    
    def delete(self, order_id: int) -> bool:
        """Elimina una orden por su ID.
        
        Args:
            order_id: ID de la orden a eliminar
        Returns:
            True si se eliminó, False si no se encontró
        """
        try:
            order_model = self.db.query(OrderModel).filter(OrderModel.id == order_id).first()
            if not order_model:
                logger.warning(f"Intento de eliminar orden {order_id} que no existe")
                return False
            
            self.db.delete(order_model)
            self.db.commit()
            logger.info(f"Orden {order_id} eliminada exitosamente")
            return True
        except SQLAlchemyError as e:
            self.db.rollback()
            logger.error(f"Error al eliminar orden {order_id}: {e}")
            raise
        
    
    def get_total_sales(self) -> float:
        """Calcula el total de ventas de todas las órdenes.

        Returns:
            float: Total de ventas redondeado a dos decimales
        Raises:
            SQLAlchemyError: Si ocurre un error al consultar la base de datos
        """

        try:
            total_sales = self.db.query(func.sum(ItemModel.price)).scalar() or 0.0
            return float(Decimal(total_sales).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        except SQLAlchemyError as e:
            logger.error(f"Error al calcular ventas totales: {e}")
            raise

    
    def get_top_products(self, limit: int = 3) -> List[dict]:
        """Obtiene los productos más vendidos.
        Args:
            limit: Número máximo de productos a retornar
        Returns:
            List[dict]: Lista de productos con nombre, cantidad vendida y total recaudado
        Raises:
            SQLAlchemyError: Si ocurre un error al consultar la base de datos
        """
        result = self.db.query(
            func.trim(ItemModel.name).label('product_name'),
            func.count(ItemModel.id).label('sales_count'),
            func.sum(ItemModel.price).label('total_revenue')
        ).group_by(func.trim(ItemModel.name))\
        .order_by(desc('sales_count'), desc('total_revenue')).limit(limit).all()
        
        return [
            {
                "product_name": product_name,
                "sales_count": sales_count,
                "total_revenue": float(Decimal(total_revenue).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)) if total_revenue else 0.0
            }
            for product_name, sales_count, total_revenue in result
        ]
    
    def _to_entity(self, model: OrderModel) -> Order:
        items = [
            Item(
                id=item.id, 
                name=item.name, 
                price=item.price
            ) 
            for item in model.items
        ]
        
        total_amount = sum(item.price for item in items)
        total_amount = float(Decimal(total_amount).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        
        return Order(
            id=model.id,
            customer_name=model.customer_name,
            created_at=model.created_at,
            items=items,
            total_amount=total_amount
        )