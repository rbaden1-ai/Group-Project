# api/schemas/reports.py
from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel


class DishPerformanceReport(BaseModel):
    dish_id: int
    dish_name: str
    category: Optional[str] = None
    total_units_sold: int
    avg_rating: Optional[Decimal] = None
    review_count: int

    class Config:
        from_attributes = True


class PromotionStatusReport(BaseModel):
    promo_id: int
    promo_code: str
    discount_pct: Decimal
    start_date: datetime
    expiration_date: datetime
    current_status: str
    times_used: int

    class Config:
        from_attributes = True


class OrderFulfillmentReport(BaseModel):
    order_id: int
    customer_name: str
    phone: Optional[str] = None
    order_type: str
    fulfillment_preference: str
    order_date: datetime
    total_price: Decimal

    class Config:
        from_attributes = True
