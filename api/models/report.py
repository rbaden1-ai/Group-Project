# api/models/models.py
from sqlalchemy import Column, ForeignKey, Integer, String, DECIMAL, DATETIME, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..dependencies.database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=True)
    default_address = Column(String(255), nullable=True)

    # Relationships
    orders = relationship("Order", back_populates="customer")
    reviews = relationship("Review", back_populates="customer")


class Promotions(Base):
    __tablename__ = "promotions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    promo_code = Column(String(50), unique=True, nullable=False)
    discount_pct = Column(DECIMAL(5, 2), nullable=False)
    start_date = Column(DATETIME, nullable=False)
    expiration_date = Column(DATETIME, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)

    # Relationships
    orders = relationship("Order", back_populates="promotion")


class Dish(Base):
    __tablename__ = "dishes"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    dish_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=True)
    price = Column(DECIMAL(10, 2), nullable=False)

    # Relationships
    order_details = relationship("OrderDetail", back_populates="dish")
    reviews = relationship("Review", back_populates="dish")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"), nullable=False)
    promo_id = Column(Integer, ForeignKey("promotions.id"), nullable=True)

    order_date = Column(DATETIME, nullable=False, server_default=func.now())
    tracking_number = Column(String(100), unique=True, nullable=False)
    order_status = Column(String(50), nullable=False, default="Pending")
    total_price = Column(DECIMAL(10, 2), nullable=False, default=0.00)
    order_type = Column(String(50), nullable=False)
    delivery_address = Column(String(255), nullable=True)
    pickup_time = Column(DATETIME, nullable=True)

    # Relationships
    customer = relationship("Customer", back_populates="orders")
    promotion = relationship("Promotions", back_populates="orders")
    order_details = relationship("OrderDetail", back_populates="order")
    payment = relationship("Payment", back_populates="order", uselist=False)


class OrderDetail(Base):
    __tablename__ = "order_details"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    menu_item_id = Column(Integer, ForeignKey("dishes.id"), nullable=False)
    amount = Column(Integer, nullable=False)
    subtotal = Column(DECIMAL(10, 2), nullable=False)
    special_instructions = Column(String(255), nullable=True)

    # Relationships
    order = relationship("Order", back_populates="order_details")
    dish = relationship("Dish", back_populates="order_details")


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    dish_id = Column(Integer, ForeignKey("dishes.id"), nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"), nullable=False)
    rating = Column(Integer, nullable=False)
    comment = Column(String(255), nullable=True)
    created_at = Column(DATETIME, nullable=False, server_default=func.now())

    # Relationships
    dish = relationship("Dish", back_populates="reviews")
    customer = relationship("Customer", back_populates="reviews")
