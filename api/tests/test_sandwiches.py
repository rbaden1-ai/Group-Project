import pytest
from ..controllers import sandwiches as controller
from ..models import sandwiches as model


@pytest.fixture
def db_session(mocker):
    return mocker.Mock()


def test_create_sandwich_with_category():
    sandwich = model.Sandwich(
        sandwich_name="Garden Veggie",
        price=9.50,
        food_category="vegan",
    )

    assert sandwich.sandwich_name == "Garden Veggie"
    assert sandwich.price == 9.50
    assert sandwich.food_category == "vegan"


def test_search_by_category(db_session):
    vegan_item = model.Sandwich(
        id=1,
        sandwich_name="Garden Veggie",
        price=9.50,
        food_category="vegan",
    )

    db_session.query.return_value.filter.return_value.all.return_value = [vegan_item]

    results = controller.search_by_category(db_session, "vegan")
    assert len(results) == 1
    assert results[0].food_category == "vegan"