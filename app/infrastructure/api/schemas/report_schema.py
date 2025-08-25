from pydantic import BaseModel
from typing import List
from .response import BaseResponse

class SalesReportItem(BaseModel):
    product_name: str
    sales_count: int
    total_revenue: float

class SalesReportResponse(BaseResponse):
    data: dict

class TopProductsResponse(BaseResponse):
    data: List[dict]