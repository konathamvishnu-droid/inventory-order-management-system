from datetime import datetime

from pydantic import BaseModel


class InventoryCreate(BaseModel):
    product_id: int
    current_stock: int = 0
    minimum_stock_level: int = 10
    maximum_stock_level: int = 100


class StockUpdate(BaseModel):
    quantity: int


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    current_stock: int
    minimum_stock_level: int
    maximum_stock_level: int
    last_updated: datetime

    class Config:
        from_attributes = True