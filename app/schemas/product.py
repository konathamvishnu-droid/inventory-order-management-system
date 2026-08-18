from decimal import Decimal

from pydantic import BaseModel

from app.models.product import ProductStatus


class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    category_id: int
    price: Decimal
    sku: str
    stock_quantity: int = 0
    status: ProductStatus = ProductStatus.ACTIVE
    image_url: str | None = None


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    category_id: int
    price: Decimal
    sku: str
    stock_quantity: int
    status: ProductStatus
    image_url: str | None = None

    class Config:
        from_attributes = True