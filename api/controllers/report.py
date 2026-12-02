# api/controllers/reports.py
from sqlalchemy.orm import Session
from sqlalchemy import func, case, literal
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from ..models import dishes as dish_model
from ..models import order_details as detail_model
from ..models import reviews as review_model
from ..models import promotions as promo_model
from ..models import orders as order_model
from ..models import customers as customer_model


def get_dish_performance(db: Session):
    try:
        total_units = func.coalesce(func.sum(detail_model.OrderDetail.amount), 0).label("total_units_sold")
        avg_rating = func.round(func.avg(review_model.Review.rating), 2).label("avg_rating")
        review_count = func.count(func.distinct(review_model.Review.id)).label("review_count")

        result = (
            db.query(
                dish_model.Dish.id.label("dish_id"),
                dish_model.Dish.dish_name,
                dish_model.Dish.category,
                total_units,
                avg_rating,
                review_count,
            )
            .outerjoin(
                detail_model.OrderDetail,
                dish_model.Dish.id == detail_model.OrderDetail.menu_item_id,
            )
            .outerjoin(
                review_model.Review,
                dish_model.Dish.id == review_model.Review.dish_id,
            )
            .group_by(
                dish_model.Dish.id,
                dish_model.Dish.dish_name,
                dish_model.Dish.category,
            )
            .order_by(total_units.asc(), avg_rating.asc())
            .all()
        )
        return result
    except SQLAlchemyError as e:
        error = str(e.__dict__.get("orig", e))
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)


def get_promotion_status(db: Session):
    try:
        current_status = case(
            (promo_model.Promotions.is_active == False, "Disabled"),
            (func.now() < promo_model.Promotions.start_date, "Scheduled"),
            (func.now() > promo_model.Promotions.expiration_date, "Expired"),
            else_="Active",
        ).label("current_status")

        times_used = func.count(order_model.Order.id).label("times_used")

        result = (
            db.query(
                promo_model.Promotions.id.label("promo_id"),
                promo_model.Promotions.promo_code,
                promo_model.Promotions.discount_pct,
                promo_model.Promotions.start_date,
                promo_model.Promotions.expiration_date,
                current_status,
                times_used,
            )
            .outerjoin(
                order_model.Order,
                promo_model.Promotions.id == order_model.Order.promo_id,
            )
            .group_by(
                promo_model.Promotions.id,
                promo_model.Promotions.promo_code,
                promo_model.Promotions.discount_pct,
                promo_model.Promotions.start_date,
                promo_model.Promotions.expiration_date,
                promo_model.Promotions.is_active,
            )
            .order_by(promo_model.Promotions.expiration_date.desc())
            .all()
        )
        return result
    except SQLAlchemyError as e:
        error = str(e.__dict__.get("orig", e))
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)


def get_order_fulfillment(db: Session):
    try:
        fulfillment_preference = case(
            (
                order_model.Order.order_type == "Delivery",
                func.coalesce(
                    order_model.Order.delivery_address,
                    customer_model.Customer.default_address,
                ),
            ),
            (
                order_model.Order.order_type == "Takeout",
                func.concat(
                    literal("Pickup at: "),
                    func.date_format(order_model.Order.pickup_time, "%Y-%m-%d %H:%i"),
                ),
            ),
            else_="Table Service",
        ).label("fulfillment_preference")

        result = (
            db.query(
                order_model.Order.id.label("order_id"),
                customer_model.Customer.full_name.label("customer_name"),
                customer_model.Customer.phone,
                order_model.Order.order_type,
                fulfillment_preference,
                order_model.Order.order_date,
                order_model.Order.total_price,
            )
            .join(
                customer_model.Customer,
                order_model.Order.customer_id == customer_model.Customer.customer_id,
            )
            .order_by(order_model.Order.order_date.desc())
            .all()
        )
        return result
    except SQLAlchemyError as e:
        error = str(e.__dict__.get("orig", e))
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
