# api/tests/test_reports.py
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from datetime import datetime
from decimal import Decimal

from ..main import app
from ..dependencies.database import get_db

client = TestClient(app)


def override_get_db_factory(mock_rows):
    def _override_get_db():
        mock_db = MagicMock()
        (
            mock_db.query.return_value
            .outerjoin.return_value
            .outerjoin.return_value
            .group_by.return_value
            .order_by.return_value
            .all.return_value
        ) = mock_rows
        (
            mock_db.query.return_value
            .outerjoin.return_value
            .group_by.return_value
            .order_by.return_value
            .all.return_value
        ) = mock_rows
        (
            mock_db.query.return_value
            .join.return_value
            .order_by.return_value
            .all.return_value
        ) = mock_rows
        yield mock_db
    return _override_get_db


def test_get_dish_performance_report():
    mock_data = [
        {
            "dish_id": 1,
            "dish_name": "Spicy Chicken Sandwich",
            "category": "Entree",
            "total_units_sold": 12,
            "avg_rating": Decimal("4.50"),
            "review_count": 4,
        }
    ]
    app.dependency_overrides[get_db] = override_get_db_factory(mock_data)

    response = client.get("/reports/dishes")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["dish_name"] == "Spicy Chicken Sandwich"
    assert data[0]["total_units_sold"] == 12

    app.dependency_overrides.clear()


def test_get_promotion_status_report():
    mock_data = [
        {
            "promo_id": 10,
            "promo_code": "WELCOME20",
            "discount_pct": Decimal("20.00"),
            "start_date": datetime(2026, 1, 1, 0, 0),
            "expiration_date": datetime(2026, 12, 31, 23, 59),
            "current_status": "Active",
            "times_used": 45,
        }
    ]
    app.dependency_overrides[get_db] = override_get_db_factory(mock_data)

    response = client.get("/reports/promotions")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["promo_code"] == "WELCOME20"
    assert data[0]["current_status"] == "Active"

    app.dependency_overrides.clear()


def test_get_order_fulfillment_report():
    mock_data = [
        {
            "order_id": 101,
            "customer_name": "Jane Doe",
            "phone": "555-0199",
            "order_type": "Delivery",
            "fulfillment_preference": "123 Main St",
            "order_date": datetime(2026, 12, 2, 10, 30),
            "total_price": Decimal("34.99"),
        }
    ]
    app.dependency_overrides[get_db] = override_get_db_factory(mock_data)

    response = client.get("/reports/orders")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["customer_name"] == "Jane Doe"
    assert data[0]["fulfillment_preference"] == "123 Main St"

    app.dependency_overrides.clear()
