from django.urls import path

from src.directions.views import HotelsView, InstitutionsView, ProtocolView, ThanksView

app_name = 'directions'

urlpatterns = [
    path('protocol/', ProtocolView.as_view(), name='protocol'),
    path('thanks/', ThanksView.as_view(), name='thanks'),
    path('institutions/', InstitutionsView.as_view(), name='institutions'),
    path('hotels/', HotelsView.as_view(), name='hotels'),
]
