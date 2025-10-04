from src.core.models.provinces import Province
from src.core.utils.db import db


def get_provinces_name_asc():
    return db.session.query(Province).order_by(Province.name).all()
