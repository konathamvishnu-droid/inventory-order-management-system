from datetime import date
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.inventory import Inventory
from app.models.order import (
    Order,
    OrderStatus
)
from app.models.payment import (
    Payment,
    PaymentStatus
)
from app.models.product import Product
from app.models.user import (
    User,
    UserRole
)
def get_admin_dashboard(
    db: Session
):

    return {
        "total_customers":
        db.query(User)
        .filter(
            User.role == UserRole.CUSTOMER
        )
        .count(),

        "total_staff":
        db.query(User)
        .filter(
            User.role == UserRole.STAFF
        )
        .count(),

        "total_products":
        db.query(Product)
        .count(),

        "total_categories":
        db.query(Category)
        .count(),

        "total_orders":
        db.query(Order)
        .count(),

        "pending_orders":
        db.query(Order)
        .filter(
            Order.status == OrderStatus.PENDING
        )
        .count(),

        "completed_orders":
        db.query(Order)
        .filter(
            Order.status == OrderStatus.DELIVERED
        )
        .count(),

        "cancelled_orders":
        db.query(Order)
        .filter(
            Order.status == OrderStatus.CANCELLED
        )
        .count(),

        "low_stock_products":
        db.query(Inventory)
        .filter(
            Inventory.current_stock
            <=
            Inventory.minimum_stock_level
        )
        .count(),

        "total_revenue":
        db.query(
            func.coalesce(
                func.sum(
                    Payment.amount
                ),
                0
            )
        )
        .filter(
            Payment.status
            == PaymentStatus.PAID
        )
        .scalar()
    }
def get_staff_dashboard(
    db: Session
):

    today = date.today()

    return {

        "total_products":
        db.query(Product).count(),

        "low_stock_products":
        db.query(Inventory)
        .filter(
            Inventory.current_stock
            <=
            Inventory.minimum_stock_level
        )
        .count(),

        "todays_orders":
        db.query(Order)
        .filter(
            func.date(
                Order.order_date
            )
            == today
        )
        .count(),

        "pending_orders":
        db.query(Order)
        .filter(
            Order.status
            == OrderStatus.PENDING
        )
        .count(),

        "completed_orders":
        db.query(Order)
        .filter(
            Order.status
            == OrderStatus.DELIVERED
        )
        .count()
    }
def get_customer_dashboard(
    db: Session,
    customer_id: int
):

    return {

        "total_orders":
        db.query(Order)
        .filter(
            Order.customer_id
            == customer_id
        )
        .count(),

        "pending_orders":
        db.query(Order)
        .filter(
            Order.customer_id
            == customer_id,
            Order.status
            == OrderStatus.PENDING
        )
        .count(),

        "completed_orders":
        db.query(Order)
        .filter(
            Order.customer_id
            == customer_id,
            Order.status
            == OrderStatus.DELIVERED
        )
        .count(),

        "cancelled_orders":
        db.query(Order)
        .filter(
            Order.customer_id
            == customer_id,
            Order.status
            == OrderStatus.CANCELLED
        )
        .count(),

        "total_amount_spent":
        db.query(
            func.coalesce(
                func.sum(
                    Order.total_amount
                ),
                Decimal("0")
            )
        )
        .filter(
            Order.customer_id
            == customer_id
        )
        .scalar()
    }