from app.api.review import (
    router as review_router
)

app.include_router(
    review_router
)