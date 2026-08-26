from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.generic import TemplateView

from src.core.block_utils import block_text, get_block
from src.directions.models import HotelPackage, HotelShot, ReviewCard, WorkItem


class DirectionPageView(TemplateView):
    template_name = 'directions/direction.html'
    direction_slug = ''
    geo_page_key = ''

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        blocks = ctx.get('site_blocks', {})
        page = self.direction_slug
        ctx['direction_slug'] = self.direction_slug
        ctx['page_title'] = block_text(
            get_block(blocks, page, 'hero_title'),
            self.direction_slug,
        )
        ctx['hero_lead'] = block_text(get_block(blocks, page, 'hero_lead'))
        ctx['gallery_title'] = block_text(
            get_block(blocks, page, 'gallery_title'),
            'Галерея',
        )
        ctx['works'] = WorkItem.objects.filter(direction=self.direction_slug, is_active=True)
        ctx['review'] = ReviewCard.objects.filter(
            direction=self.direction_slug,
            is_active=True,
        ).first()
        ctx['lead_source'] = self.direction_slug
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
        ctx['packages'] = HotelPackage.objects.filter(is_active=True)
        ctx['shots'] = HotelShot.objects.filter(is_active=True)
        ctx['lead_source'] = 'hotels'
        ctx['hotels_geo_text'] = block_text(
            get_block(blocks, 'hotels', 'geo_text'),
            'Покажемо обʼєкти поблизу та розрахуємо логістику до вашої локації.',
        )
        return ctx
