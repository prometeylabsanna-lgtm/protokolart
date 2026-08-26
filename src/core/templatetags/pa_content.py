from django import template

from src.core.block_utils import block_alt, block_image, block_text, block_url, get_block
from src.core.i18n_utils import localized_field

register = template.Library()


@register.simple_tag(takes_context=True)
def block_value(context, page, key, fallback=''):
    blocks = context.get('site_blocks', {})
    block = blocks.get(f'{page}.{key}')
    return block_text(block, fallback)


@register.simple_tag(takes_context=True)
def block_media_url(context, page, key, fallback=''):
    blocks = context.get('site_blocks', {})
    block = blocks.get(f'{page}.{key}')
    return block_url(block, fallback)


@register.simple_tag(takes_context=True)
def block_image_url(context, page, key):
    blocks = context.get('site_blocks', {})
    block = blocks.get(f'{page}.{key}')
    image = block_image(block)
    return image.url if image else ''


@register.simple_tag(takes_context=True)
def block_image_alt(context, page, key, fallback=''):
    blocks = context.get('site_blocks', {})
    block = blocks.get(f'{page}.{key}')
    return block_alt(block, fallback)


@register.simple_tag(takes_context=True)
def switch_language_url(context, lang_code: str) -> str:
    path = context['request'].path
    if lang_code == 'uk':
        if path.startswith('/en/'):
            return path[3:] or '/'
        if path == '/en':
            return '/'
        return path
    if path.startswith('/en'):
        return path
    return '/en' + ('' if path == '/' else path)


@register.filter
def localized(obj, field_base: str) -> str:
    if obj is None:
        return ''
    return localized_field(obj, field_base)
