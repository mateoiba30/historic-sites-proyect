from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import db, BaseModel

if TYPE_CHECKING:
    from .users import User
    from .sites import Site


class UserFavouriteSite(BaseModel):
    __tablename__ = "users_favourite_sites"

    user_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"),
        primary_key=True,
        nullable=False,
    )
    site_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("sites.id", ondelete="CASCADE", onupdate="CASCADE"),
        primary_key=True,
        nullable=False,
    )

    # Relaciones:
    user: Mapped["User"] = relationship("User", back_populates="favourite_sites")
    site: Mapped["Site"] = relationship("Site", back_populates="favourite_users")
