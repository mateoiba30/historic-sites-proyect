from src.core.models.site_categories import SiteCategory
from src.core.utils.db import db


def get_categories_name_asc():
    return db.session.query(SiteCategory).order_by(SiteCategory.name).all()
