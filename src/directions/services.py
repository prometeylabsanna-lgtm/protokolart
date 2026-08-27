from src.directions.models import ReviewCard, WorkItem
from src.geo.models import Region


def _default_region() -> Region | None:
    return Region.objects.filter(code='default', is_active=True).first()


def works_for_direction(direction: str, region: Region | None):
    base = WorkItem.objects.filter(direction=direction, is_active=True)
    if region:
        regional = base.filter(region=region)
        if regional.exists():
            return regional
    default_region = _default_region()
    if default_region:
        fallback = base.filter(region=default_region)
        if fallback.exists():
            return fallback
    return base.filter(region__isnull=True)


def review_for_direction(direction: str, region: Region | None) -> ReviewCard | None:
    base = ReviewCard.objects.filter(direction=direction, is_active=True)
    if region:
        review = base.filter(region=region).first()
        if review:
            return review
    default_region = _default_region()
    if default_region:
        review = base.filter(region=default_region).first()
        if review:
            return review
    return base.filter(region__isnull=True).first()
