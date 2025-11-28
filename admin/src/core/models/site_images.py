from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.db import BaseModel, db
from src.core.utils.upload import get_presigned_image_url

if TYPE_CHECKING:
    from .sites import Site


class SiteImage(BaseModel):
    __tablename__ = "site_images"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    site_id: Mapped[int] = mapped_column(db.ForeignKey("sites.id"), nullable=False)
    # campos propios
    image_url: Mapped[str] = mapped_column(db.String(255), nullable=False)
    title: Mapped[str] = mapped_column(db.String(100), nullable=True)
    description: Mapped[str] = mapped_column(db.String(255), nullable=True)
    is_cover: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=False)
    order: Mapped[int] = mapped_column(db.Integer, nullable=False, default=0)

    created_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False,
    )

    # dejamos el is_active como opción para soft-delete (por si quieren)
    # is_active: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=True)

    # Relación:
    site: Mapped["Site"] = relationship(back_populates="images")

    @property
    def presigned_image_url(self) -> str:
        """Genera una URL pre-firmada para acceder a la imagen almacenada."""
        return get_presigned_image_url(self.image_url)
