from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .users import User


class FeatureFlag(BaseModel):
    __tablename__ = "feature_flags"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(db.String(128), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(db.Text, nullable=False)
    is_active: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=True)
    maintenance_message: Mapped[str] = mapped_column(db.String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        db.DateTime, server_default=db.func.current_timestamp(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime, server_default=db.func.current_timestamp(), nullable=False
    )
    updated_by: Mapped[int] = mapped_column(
        db.BigInteger, db.ForeignKey("users.id"), nullable=True
    )

    updater: Mapped["User"] = relationship("User")
