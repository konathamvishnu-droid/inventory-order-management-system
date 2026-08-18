from datetime import datetime

from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    product_id: int
    customer_id: int
    order_id: int
    rating: int = Field(
        ge=1,
        le=5
    )
    review: str


class ReviewUpdate(BaseModel):
    rating: int = Field(
        ge=1,
        le=5
    )
    review: str


class ReviewResponse(BaseModel):
    id: int
    product_id: int
    customer_id: int
    order_id: int
    rating: int
    review: str
    created_at: datetime

    class Config:
        from_attributes = True