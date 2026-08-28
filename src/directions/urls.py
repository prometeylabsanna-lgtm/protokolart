from django.urls import path
from django.views.generic import RedirectView

from src.directions.views import HotelsView, InstitutionsView, ProtocolView, ThanksView

app_name = 'directions'

urlpatterns = [
    path('storinka_protokol/', ProtocolView.as_view(), name='protocol'),
    path('storinka_podyaky/', ThanksView.as_view(), name='thanks'),
    path('storinka_muzei/', InstitutionsView.as_view(), name='institutions'),
    path('storinka_goteli/', HotelsView.as_view(), name='hotels'),
    # Старі URL → нові
    path(
        'protocol/',
        RedirectView.as_view(pattern_name='directions:protocol', permanent=True),
    ),
    path(
        'thanks/',
        RedirectView.as_view(pattern_name='directions:thanks', permanent=True),
    ),
    path(
        'institutions/',
        RedirectView.as_view(pattern_name='directions:institutions', permanent=True),
    ),
    path(
        'hotels/',
        RedirectView.as_view(pattern_name='directions:hotels', permanent=True),
    ),
]
