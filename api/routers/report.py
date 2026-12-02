# api/routers/reports.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..controllers import reports as controller
from ..schemas import reports as schema
from ..dependencies.database import get_db

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/dishes", response_model=List[schema.DishPerformanceReport])
def read_dish_performance(db: Session = Depends(get_db)):
    return controller.get_dish_performance(db=db)


@router.get("/promotions", response_model=List[schema.PromotionStatusReport])
def read_promotion_status(db: Session = Depends(get_db)):
    return controller.get_promotion_status(db=db)


@router.get("/orders", response_model=List[schema.OrderFulfillmentReport])
def read_order_fulfillment(db: Session = Depends(get_db)):
    return controller.get_order_fulfillment(db=db)
