from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views import View
from django.views.generic import TemplateView

from src.core.block_utils import block_text, get_block
from src.core.gallery_cases import localized_gallery_cases
from src.core.models import FAQItem
from src.directions.models import DirectionSlug, ReviewCard


class HealthCheckView(View):
    def get(self, request: HttpRequest) -> JsonResponse:
        return JsonResponse({'status': 'ok'})


def page_not_found(request: HttpRequest, exception: Exception) -> HttpResponse:
    return render(request, 'errors/404.html', status=404)


class HomeView(TemplateView):
    template_name = 'core/home.html'
    geo_page_key = 'home'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        blocks = ctx.get('site_blocks', {})
        ctx['page_title'] = block_text(
            get_block(blocks, 'home', 'hero_title'),
            'ПроТокол Арт',
        )
        ctx['featured_review'] = ReviewCard.objects.filter(
            direction=DirectionSlug.HOME,
            is_active=True,
        ).first()
        ctx['faqs'] = FAQItem.objects.filter(is_active=True)
        ctx['direction_cards'] = [
            {
                'slug': 'protocol',
                'url_name': 'directions:protocol',
                'teaser_key': 'protocol_teaser',
                'image_key': 'protocol_image',
            },
            {
                'slug': 'thanks',
                'url_name': 'directions:thanks',
                'teaser_key': 'thanks_teaser',
                'image_key': 'thanks_image',
            },
            {
                'slug': 'institutions',
                'url_name': 'directions:institutions',
                'teaser_key': 'institutions_teaser',
                'image_key': 'institutions_image',
            },
        ]
        ctx['lead_source'] = 'home'
        return ctx


class GalleryView(TemplateView):
    template_name = 'core/gallery.html'
    geo_page_key = 'home'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        lang = self.request.LANGUAGE_CODE or 'uk'
        ctx['page_title'] = _('Галерея')
        ctx['page_lead'] = _(
            'Реальні проєкти майстерні: фото робіт, опис задачі та відгуки клієнтів.'
        )
        ctx['cases'] = localized_gallery_cases(lang)
        ctx['breadcrumb_home'] = reverse('core:home')
        ctx['breadcrumb_home_label'] = _('Вітрина')
        ctx['lead_source'] = 'gallery'
        return ctx
