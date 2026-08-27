from django.conf import settings

from src.core.i18n_utils import localized_field
from src.geo.models import GeoContext, Region


def get_active_region(request):
    code = request.COOKIES.get(settings.GEO_COOKIE_NAME)
    if not code:
        return Region.objects.filter(code=settings.GEO_DEFAULT_REGION_CODE).first()
    return Region.objects.filter(code=code, is_active=True).first()


def set_region_cookie(response, region_code: str):
    response.set_cookie(
        settings.GEO_COOKIE_NAME,
        region_code,
        max_age=settings.GEO_COOKIE_MAX_AGE,
        samesite='Lax',
        secure=not settings.DEBUG,
        httponly=False,
    )
    return response


def breadcrumb_label_for_page(request, page_key: str, fallback: str = '') -> str:
    region = get_active_region(request)
    if not region:
        return fallback
    context_obj = GeoContext.objects.filter(region=region, page_key=page_key).first()
    if not context_obj:
        return fallback
    headline = localized_field(context_obj, 'headline')
    if not headline:
        return fallback
    return headline.split(' — ', 1)[0].strip() or fallback
