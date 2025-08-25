from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class OrderModel(Base):
    """
    Modelo de base de datos para la entidad Order."""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now())
    
    items = relationship("ItemModel", back_populates="order", cascade="all, delete-orphan")

class ItemModel(Base):
    """
    Modelo de base de datos para la entidad Item."""
    __tablename__ = "items"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    order_id = Column(Integer, ForeignKey("orders.id"))
    
    order = relationship("OrderModel", back_populates="items")