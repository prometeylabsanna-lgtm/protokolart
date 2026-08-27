from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.generic import TemplateView

from src.core.block_utils import block_text, get_block
from src.directions.models import HotelPackage, HotelShot
from src.directions.services import review_for_direction, works_for_direction
from src.geo.services import breadcrumb_label_for_page, get_active_region

DIRECTION_PAGE_LABELS = {
    'protocol': _('Протокольні проєкти'),
    'thanks': _('Подяки та грамоти'),
    'institutions': _('Установи та бізнес'),
}


class DirectionPageView(TemplateView):
    template_name = 'directions/direction.html'
    direction_slug = ''
    geo_page_key = ''

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        blocks = ctx.get('site_blocks', {})
        page = self.direction_slug
        page_label = DIRECTION_PAGE_LABELS.get(page, page)
        ctx['direction_slug'] = self.direction_slug
        ctx['page_title'] = block_text(
            get_block(blocks, page, 'hero_title'),
            page_label,
        )
        ctx['hero_lead'] = block_text(get_block(blocks, page, 'hero_lead'))
        ctx['gallery_title'] = block_text(
            get_block(blocks, page, 'gallery_title'),
            'Галерея',
        )
        ctx['breadcrumb_label'] = breadcrumb_label_for_page(
            self.request,
            self.geo_page_key or page,
            page_label,
        )
        region = get_active_region(self.request)
        ctx['works'] = works_for_direction(self.direction_slug, region)
        ctx['review'] = review_for_direction(self.direction_slug, region)
        ctx['lead_source'] = self.direction_slug
        ctx['breadcrumb_home'] = reverse('core:home')
        ctx['breadcrumb_home_label'] = _('Вітрина')
        return ctx


class ProtocolView(DirectionPageView):
    template_name = 'directions/protocol.html'
    direction_slug = 'protocol'
    geo_page_key = 'protocol'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['gallery_title'] = block_text(
            get_block(ctx.get('site_blocks', {}), 'protocol', 'gallery_title'),
            _('Приклади робіт'),
        )
        return ctx


class ThanksView(DirectionPageView):
    direction_slug = 'thanks'
    geo_page_key = 'thanks'


class InstitutionsView(DirectionPageView):
    direction_slug = 'institutions'
    geo_page_key = 'institutions'


class HotelsView(TemplateView):
    template_name = 'directions/hotels.html'
    geo_page_key = 'hotels'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        blocks = ctx.get('site_blocks', {})
        ctx['page_title'] = block_text(
            get_block(blocks, 'hotels', 'hero_title'),
            'Для готелів та колиб',
        )
        ctx['page_lead'] = block_text(get_block(blocks, 'hotels', 'hero_lead'))
        ctx['packages'] = HotelPackage.objects.filter(is_active=True)
        ctx['shots'] = HotelShot.objects.filter(is_active=True)
        ctx['lead_source'] = 'hotels'
        ctx['hotels_geo_text'] = block_text(
            get_block(blocks, 'hotels', 'geo_text'),
            'Покажемо обʼєкти поблизу та розрахуємо логістику до вашої локації.',
        )
        ctx['breadcrumb_label'] = breadcrumb_label_for_page(
            self.request,
            'hotels',
            _('Для готелів та колиб'),
        )
        ctx['breadcrumb_home'] = reverse('core:home')
        ctx['breadcrumb_home_label'] = _('Вітрина')
        return ctx
