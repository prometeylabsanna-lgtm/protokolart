from django.urls import path

from src.leads.views import GeoRegionSetView, LeadCreateView, ThankYouView

app_name = 'leads'

urlpatterns = [
    path('leads/', LeadCreateView.as_view(), name='create'),
    path('thank-you/', ThankYouView.as_view(), name='thank_you'),
    path('geo/set/<slug:region_code>/', GeoRegionSetView.as_view(), name='geo_set'),
]
