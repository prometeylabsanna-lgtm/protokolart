from django.conf import settings

from src.geo.models import Region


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
