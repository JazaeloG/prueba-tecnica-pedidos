from datetime import datetime

from app.domain.entities.order_entity import Order
from app.domain.entities.item_entity import Item
from app.infrastructure.database.repositories.sql_order_repository import SQLOrderRepository

def test_get_by_id_existing_order(db_session):
    """Test obtener orden existente por ID."""
    repo = SQLOrderRepository(db_session)
    
    order = Order(
        customer_name="Test Customer",
        created_at=datetime.now(),
        items=[Item(name="Product", price=10.0)]
    )
    created_order = repo.create(order)
    
    result = repo.get_by_id(created_order.id)
    
    assert result is not None
    assert result.id == created_order.id
    assert result.customer_name == "Test Customer"

def test_get_by_id_non_existing_order(db_session):
    """Test obtener orden no existente retorna None."""
    repo = SQLOrderRepository(db_session)
    result = repo.get_by_id(999)
    assert result is None

def test_create_order_success(db_session):
    """Test creación exitosa de orden."""
    repo = SQLOrderRepository(db_session)
    
    order = Order(
        customer_name="Test Customer",
        created_at=datetime.now(),
        items=[
            Item(name="Product 1", price=10.99),
            Item(name="Product 2", price=5.50)
        ]
    )
    
    result = repo.create(order)
    
    assert result.id is not None
    assert result.customer_name == "Test Customer"
    assert len(result.items) == 2
    assert result.total_amount == 16.49

def test_delete_existing_order(db_session):
    """Test eliminar orden existente."""
    repo = SQLOrderRepository(db_session)
    
    order = Order(
        customer_name="To Delete",
        created_at=datetime.now(),
        items=[Item(name="Product", price=15.0)]
    )
    created_order = repo.create(order)
    
    result = repo.delete(created_order.id)
    assert result is True
    
    assert repo.get_by_id(created_order.id) is None

def test_get_total_sales(db_session):
    """Test cálculo de ventas totales."""
    repo = SQLOrderRepository(db_session)
    
    order1 = Order(
        customer_name="Customer 1",
        created_at=datetime.now(),
        items=[Item(name="A", price=10.0), Item(name="B", price=20.0)]
    )
    order2 = Order(
        customer_name="Customer 2",
        created_at=datetime.now(),
        items=[Item(name="C", price=15.5)]
    )
    
    repo.create(order1)
    repo.create(order2)
    
    total_sales = repo.get_total_sales()
    assert total_sales == 45.5 

def test_get_top_products(db_session):
    """Test obtener productos más vendidos."""
    repo = SQLOrderRepository(db_session)
    
    order1 = Order(
        customer_name="C1",
        created_at=datetime.now(),
        items=[
            Item(name="Laptop", price=1000.0),
            Item(name="Mouse", price=25.0),
            Item(name="Laptop", price=1000.0)
        ]
    )
    order2 = Order(
        customer_name="C2",
        created_at=datetime.now(),
        items=[Item(name="Mouse", price=25.0)]
    )
    
    repo.create(order1)
    repo.create(order2)
    
    top_products = repo.get_top_products(limit=2)
    
    assert len(top_products) == 2
    
    product_names = [p["product_name"] for p in top_products]
    assert "Laptop" in product_names
    assert "Mouse" in product_names
    
    for product in top_products:
        if product["product_name"] == "Laptop":
            assert product["sales_count"] == 2
            assert product["total_revenue"] == 2000.0
        elif product["product_name"] == "Mouse":
            assert product["sales_count"] == 2
            assert product["total_revenue"] == 50.0