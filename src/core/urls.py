from django.urls import path

from src.core.views import GalleryView, HomeView

app_name = 'core'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('gallery/', GalleryView.as_view(), name='gallery'),
]
