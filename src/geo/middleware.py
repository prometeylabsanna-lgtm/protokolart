from django.utils.deprecation import MiddlewareMixin


class GeoRegionMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        view_cls = getattr(view_func, 'view_class', None)
        if view_cls is not None and hasattr(view_cls, 'geo_page_key'):
            request.geo_page_key = view_cls.geo_page_key
        elif hasattr(view_func, 'geo_page_key'):
            request.geo_page_key = view_func.geo_page_key
        else:
            request.geo_page_key = 'home'
        return None
