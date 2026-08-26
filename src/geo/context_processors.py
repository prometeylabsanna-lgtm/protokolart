from django.utils import translation

from src.core.i18n_utils import localized_field
from src.geo.models import GeoContext, Region
from src.geo.services import get_active_region


def geo_context(request):
    region = get_active_region(request)
    page_key = getattr(request, 'geo_page_key', 'home')
    context_obj = None
    if region:
        context_obj = GeoContext.objects.filter(
            region=region,
            page_key=page_key,
        ).first()
    lang = translation.get_language() or 'uk'
    headline = ''
    body = ''
    if context_obj:
        headline = localized_field(context_obj, 'headline')
        body = localized_field(context_obj, 'body')
    elif region:
        headline = region.get_display_name()
    return {
        'geo_region': region,
        'geo_headline': headline,
        'geo_body': body,
        'geo_regions': Region.objects.filter(is_active=True),
    }
