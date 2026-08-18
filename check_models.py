from app.core.database import Base
from app import models

print("Tables:")
for table in Base.metadata.tables:
    print("-", table)