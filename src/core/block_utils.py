from django.utils import translation

from src.core.models import SiteBlock


def get_block(blocks: dict, page: str, key: str) -> SiteBlock | None:
    return blocks.get(f'{page}.{key}')


def block_text(block: SiteBlock | None, fallback: str = '') -> str:
    if not block:
        return fallback
    lang = translation.get_language() or 'uk'
    value = block.text_en if lang.startswith('en') else block.text_uk
    return value or fallback


def block_visible(block: SiteBlock | None, default: bool = True) -> bool:
    if block is None:
        return default
    return block.is_visible


def block_url(block: SiteBlock | None, fallback: str = '') -> str:
    if not block or not block.url:
        return fallback
    return block.url


def block_image(block: SiteBlock | None):
    if not block or not block.image:
        return None
    return block.image


def block_alt(block: SiteBlock | None, fallback: str = '') -> str:
    if not block:
        return fallback
    lang = translation.get_language() or 'uk'
    value = block.alt_en if lang.startswith('en') else block.alt_uk
    return value or fallback
