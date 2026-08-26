from django.core.cache import cache

from src.core.models import SiteBlock, SiteSettings


def site_globals(request):
    settings_obj = SiteSettings.load()
    blocks = cache.get('site_blocks')
    if blocks is None:
        blocks = {
            f'{block.page}.{block.key}': block
            for block in SiteBlock.objects.all()
        }
        cache.set('site_blocks', blocks, 300)
    return {
        'site_settings': settings_obj,
        'site_blocks': blocks,
    }
