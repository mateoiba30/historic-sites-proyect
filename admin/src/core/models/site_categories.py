from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import db
from src.core.utils.db import BaseModel
import enum
from datetime import datetime, UTC


class ConservationStatus(enum.Enum):
    GOOD = "Good"
    REGULAR = "Regular"
    POOR = "Poor"


class SiteCategory(BaseModel):
    __tablename__ = "site_categories"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(db.String(128), nullable=False, unique=True)
