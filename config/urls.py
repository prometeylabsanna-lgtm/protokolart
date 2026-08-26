from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

from src.core.views import HealthCheckView

urlpatterns = [
    path('healthz/', HealthCheckView.as_view(), name='healthz'),
    path('i18n/', include('django.conf.urls.i18n')),
    path('tinymce/', include('tinymce.urls')),
]

urlpatterns += i18n_patterns(
    path('', include('src.core.urls')),
    path('', include('src.directions.urls')),
    path('', include('src.blog.urls')),
    path('', include('src.leads.urls')),
    path(
        '404/',
        TemplateView.as_view(template_name='errors/404.html'),
        name='404_preview',
    ),
    prefix_default_language=False,
)

handler404 = 'src.core.views.page_not_found'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [path('admin/', admin.site.urls)]
