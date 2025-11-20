from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.utils.db import db
from src.core.utils.db import BaseModel
import enum
from typing import TYPE_CHECKING
from datetime import datetime, UTC
from src.core.models.sites_tags import sites_tags
from geoalchemy2 import Geometry, WKTElement
from geoalchemy2.shape import to_shape


if TYPE_CHECKING:
    from .site_events import SiteEvent
    from .site_categories import SiteCategory
    from .tags import Tag
    from .provinces import Province
    from .site_images import SiteImage
    from .reviews import Review
    from .users_favourite_sites import UserFavouriteSite
    from .site_views import SiteView


class ConservationStatus(enum.Enum):
    GOOD = "Good"
    REGULAR = "Regular"
    POOR = "Poor"  # Cambiado de BAD a POOR para coincidir con BD


class Site(BaseModel):
    __tablename__ = "sites"

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(db.String(128), nullable=False)
    province_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("provinces.id", ondelete="RESTRICT", onupdate="RESTRICT"),
        nullable=False,
    )
    city: Mapped[str] = mapped_column(db.String(128), nullable=False)
    short_description: Mapped[str] = mapped_column(db.String(255), nullable=False)
    full_description: Mapped[str] = mapped_column(db.Text, nullable=False)
    location: Mapped[WKTElement] = mapped_column(
        Geometry(geometry_type="POINT", srid=4326), nullable=False
    )
    conservation_status: Mapped[ConservationStatus] = mapped_column(
        "ConservationStatus",
        db.Enum(ConservationStatus, name="conservation_status"),
        nullable=False,
    )
    inauguration_date: Mapped[int] = mapped_column(db.BigInteger, nullable=False)
    category_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("site_categories.id", ondelete="RESTRICT", onupdate="RESTRICT"),
        nullable=False,
    )
    is_visible: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=False)
    is_active: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False,
    )

    # Relaciones:
    province: Mapped["Province"] = relationship("Province", back_populates="sites")
    events: Mapped[List["SiteEvent"]] = relationship(back_populates="site")
    category: Mapped["SiteCategory"] = relationship(
        "SiteCategory", back_populates="sites"
    )
    tags: Mapped[List["Tag"]] = relationship(
        "Tag", secondary=sites_tags, back_populates="sites"
    )
    images: Mapped[List["SiteImage"]] = relationship("SiteImage", back_populates="site")
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="site")
    favourite_users: Mapped[List["UserFavouriteSite"]] = relationship(
        "UserFavouriteSite", back_populates="site"
    )
    views: Mapped[List["SiteView"]] = relationship("SiteView", back_populates="site")

    @property
    def lat(self) -> float:
        """Retorna la latitud del sitio histórico"""
        return to_shape(self.location).y

    @property
    def lng(self) -> float:
        """Retorna la longitud del sitio histórico"""
        return to_shape(self.location).x

    @property
    def cover_image(self) -> "SiteImage":
        """Retorna la imagen de portada del sitio."""
        return next((img for img in self.images if img.is_cover))

    @property
    def cover_image_url(self) -> str:
        """Retorna la URL de la portada"""
        return self.cover_image.presigned_image_url

    @property
    def rating_amount(self) -> int:
        """Retorna la cantidad de reseñas aprobadas del sitio"""
        from .reviews import ReviewStatus

        return sum(
            1 for review in self.reviews if review.status == ReviewStatus.APPROVED
        )

    @property
    def rating_avg(self) -> float:
        """Retorna el promedio de rating de las reseñas aprobadas del sitio"""
        from .reviews import ReviewStatus

        approved_reviews = [
            review for review in self.reviews if review.status == ReviewStatus.APPROVED
        ]
        if not approved_reviews:
            return 0
        return sum(review.rating for review in approved_reviews) / len(approved_reviews)
