import logging
from src.core.utils.db import db
from src.core.models.sites import Site
from src.core.models.site_events import SiteEvent, SiteEventTypes
from typing import Optional, Dict, Any
from src.core.models.sites import ConservationStatus
from typing import List
from src.core.models.tags import Tag


def create_site(
    name: str,
    short_description: str,
    full_description: str,
    conservation_status: ConservationStatus,
    inauguration_date: int,
    category_id: int,
    is_visible: bool,
    tags_ids: List[int],
):
    print(
        name,
        short_description,
        full_description,
        conservation_status,
        inauguration_date,
        category_id,
        is_visible,
        tags_ids,
    )

    # Create the site object
    site = Site(
        name=name,
        short_description=short_description,
        full_description=full_description,
        conservation_status=ConservationStatus(conservation_status),
        inauguration_date=inauguration_date,
        category_id=category_id,
        is_visible=is_visible,
    )

    # Add the tags related to the site in the pivot table

    # Add the tags to the site
    tags = db.session.query(Tag).filter(Tag.id.in_(tags_ids)).all()
    site.tags = tags
    db.session.add(site)
    db.session.commit()

    return site


def get_sites_filtered():
    sites = db.session.query(Site).all()
    return sites
