from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.generic import TemplateView

from src.core.block_utils import block_text, get_block
from src.directions.services import review_for_direction, works_for_direction
from src.geo.services import breadcrumb_label_for_page, get_active_region

DIRECTION_PAGE_LABELS = {
    'protocol': _('Протокольні проєкти'),
    'thanks': _('Подяки та грамоти'),
    'institutions': _('Установи та бізнес'),
    'hotels': _('Для готелів та колиб'),
}

DIRECTION_CTA = {
    'protocol': {
        'title': _('Потрібен розрахунок протокольного комплекту?'),
        'run': _('від одного примірника'),
        'review_alt': _('Приклад протокольної роботи на дереві'),
        'hero_fallback': 'images/protocol-hero.jpg',
        'gallery_fallback': _('Приклади робіт'),
    },
    'thanks': {
        'title': _('Потрібен розрахунок подяк чи грамот?'),
        'run': _('від одного примірника'),
        'review_alt': _('Приклад подяки або грамоти на дереві'),
        'hero_fallback': 'images/thanks-hero.jpg',
        'gallery_fallback': _('Приклади робіт'),
    },
    'institutions': {
        'title': _('Потрібен розрахунок для музею чи установи?'),
        'run': _('від однієї роботи'),
        'review_alt': _('Приклад робіт для музею або установи'),
        'hero_fallback': 'images/institutions-hero.jpg',
        'gallery_fallback': _('Приклади робіт'),
    },
    'hotels': {
        'title': _('Потрібен розрахунок для готелю чи колиби?'),
        'run': _('від 10 робіт · серія'),
        'review_alt': _('Приклад оформлення готелю чи колиби'),
        'hero_fallback': 'images/hotels-hero.jpg',
        'gallery_fallback': _('Приклади робіт'),
    },
}

MIN_GALLERY_SLOTS = 5


class DirectionPageView(TemplateView):
    template_name = 'directions/direction_page.html'
    direction_slug = ''
    geo_page_key = ''

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        blocks = ctx.get('site_blocks', {})
        page = self.direction_slug
        page_label = DIRECTION_PAGE_LABELS.get(page, page)
        cta = DIRECTION_CTA.get(page, {})
        ctx['direction_slug'] = page
        ctx['hero_page'] = page
        ctx['hero_fallback_static'] = cta.get('hero_fallback', '')
        ctx['page_title'] = block_text(
            get_block(blocks, page, 'hero_title'),
            page_label,
        )
        ctx['hero_lead'] = block_text(get_block(blocks, page, 'hero_lead'))
        ctx['gallery_title'] = block_text(
            get_block(blocks, page, 'gallery_title'),
            cta.get('gallery_fallback', _('Галерея')),
        )
        ctx['review_image_alt'] = cta.get('review_alt', _('Приклад роботи на дереві'))
        ctx['breadcrumb_label'] = breadcrumb_label_for_page(
            self.request,
            self.geo_page_key or page,
            page_label,
        )
        region = get_active_region(self.request)
        works = list(works_for_direction(page, region))
        ctx['works'] = works
        ctx['gallery_placeholders'] = range(max(0, MIN_GALLERY_SLOTS - len(works)))
        ctx['review'] = review_for_direction(page, region)
        ctx['lead_source'] = page
        ctx['breadcrumb_home'] = reverse('core:home')
        ctx['breadcrumb_home_label'] = _('Вітрина')
        return ctx


class ProtocolView(DirectionPageView):
    direction_slug = 'protocol'
    geo_page_key = 'protocol'


class ThanksView(DirectionPageView):
    direction_slug = 'thanks'
    geo_page_key = 'thanks'


class InstitutionsView(DirectionPageView):
    direction_slug = 'institutions'
    geo_page_key = 'institutions'


class HotelsView(DirectionPageView):
    direction_slug = 'hotels'
    geo_page_key = 'hotels'
