from app.domain.repositories.order_repository import OrderRepository

class ReportUseCases:
    
    def __init__(self, order_repository: OrderRepository):
        self.order_repository = order_repository
    
    def get_total_sales(self) -> float:
        return self.order_repository.get_total_sales()
    
    def get_top_products(self, limit: int = 3) -> list:
        return self.order_repository.get_top_products(limit)