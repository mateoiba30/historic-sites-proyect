from typing import List, Optional
from geoalchemy2 import WKTElement
from datetime import datetime
from os import getenv
from src.core.models.sites import ConservationStatus
from src.core.models.sites import Site
from src.core.services.tags_service import get_tags_by_ids
from src.core.utils.db import db
from src.core.models.site_events import SiteEvent, SiteEventTypes


def get_site_events_filtered(
    site_id: int,
    page: int = 1,
    event_type: str = "",
    from_date: str = None,
    to_date: str = None,
    user_id: int = None,
):
    query = db.session.query(SiteEvent).filter_by(site_id=site_id)
    query = query.order_by(SiteEvent.created_at.desc())

    if event_type:
        query = query.filter_by(event_type=SiteEventTypes(event_type))

    if user_id:
        query = query.filter_by(user_id=user_id)

    # Filtro por rango de fechas de registro
    if from_date and from_date.strip():
        try:
            start_date = datetime.strptime(from_date, "%Y-%m-%d")
            # Convertir a datetime al inicio del día
            start_datetime = datetime.combine(start_date.date(), datetime.min.time())
            query = query.filter(SiteEvent.created_at >= start_datetime)
        except ValueError:
            pass

    if to_date and to_date.strip():
        try:
            end_date = datetime.strptime(to_date, "%Y-%m-%d")
            # Convertir a datetime al final del día
            end_datetime = datetime.combine(end_date.date(), datetime.max.time())
            query = query.filter(SiteEvent.created_at <= end_datetime)
        except ValueError:
            pass

    return query.paginate(
        page=page, per_page=int(getenv("PAGINATION_SIZE", 24)), error_out=False
    )


def create_site_event(site_id: int, user_id: int, events: List[SiteEventTypes]):
    for event in events:
        site_event = SiteEvent(site_id=site_id, user_id=user_id, event_type=event)
        db.session.add(site_event)
    db.session.commit()
    return True
