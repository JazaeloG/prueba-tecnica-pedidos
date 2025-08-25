from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.errors import handle_app_error
from app.application.use_cases.report_use_case import ReportUseCases
from app.infrastructure.database.repositories.sql_order_repository import SQLOrderRepository

router = APIRouter(prefix="/reports", tags=["reports"])

@router.get("/sales")
def get_sales_report(db: Session = Depends(get_db)):
    try:
        repository = SQLOrderRepository(db)
        use_case = ReportUseCases(repository)
        
        total_sales = use_case.get_total_sales()
        return {"total_sales": total_sales}
        
    except Exception as e:
        handle_app_error(e)

@router.get("/top-products")
def get_top_products(db: Session = Depends(get_db)):
    try:
        repository = SQLOrderRepository(db)
        use_case = ReportUseCases(repository)
        
        top_products = use_case.get_top_products(limit=3)
        return {"top_products": top_products}
        
    except Exception as e:
        handle_app_error(e)