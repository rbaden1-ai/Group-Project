from . import orders, order_details, customer, sandwiches, resources, recipes, payment, promotions, review
from ..dependencies.database import engine


def index():
    customer.Base.metadata.create_all(engine)
    promotions.Base.metadata.create_all(engine)
    sandwiches.Base.metadata.create_all(engine)
    resources.Base.metadata.create_all(engine)
    recipes.Base.metadata.create_all(engine)
    orders.Base.metadata.create_all(engine)
    order_details.Base.metadata.create_all(engine)
    payment.Base.metadata.create_all(engine)
    review.Base.metadata.create_all(engine)