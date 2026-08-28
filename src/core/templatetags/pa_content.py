from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe
import re

from src.core.block_utils import block_alt, block_image, block_text, block_url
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


@register.filter(is_safe=True)
def accent_second_word(value) -> str:
    """Accent 2nd word if exactly 2 words; otherwise accent the last word."""
    text = str(value or '').strip()
    if not text:
        return ''
    parts = text.split()
    if len(parts) < 2:
        return escape(text)
    accent_idx = 1 if len(parts) == 2 else len(parts) - 1
    out = []
    for i, part in enumerate(parts):
        safe = escape(part)
        if i == accent_idx:
            out.append(f'<span class="text-accent">{safe}</span>')
        else:
            out.append(safe)
    return mark_safe(' '.join(out))


_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')


def _inline_links(text: str) -> str:
    parts: list[str] = []
    last = 0
    for match in _LINK_RE.finditer(text):
        parts.append(escape(text[last:match.start()]))
        label, href = match.group(1), match.group(2).strip()
        allowed = href.startswith('/') or href.startswith('https://protokolart.com.ua')
        if allowed and not href.startswith('//'):
            parts.append(f'<a href="{escape(href)}">{escape(label)}</a>')
        else:
            parts.append(escape(match.group(0)))
        last = match.end()
    parts.append(escape(text[last:]))
    return ''.join(parts)


@register.filter(is_safe=True)
def blog_richtext(value) -> str:
    """Render blog body: ## / ### headings, paragraphs, [label](/path/) links."""
    text = str(value or '').replace('\r\n', '\n').strip()
    if not text:
        return ''

    blocks: list[str] = []
    paragraph: list[str] = []

    def flush_paragraph() -> None:
        if not paragraph:
            return
        blocks.append(f'<p>{_inline_links(" ".join(paragraph))}</p>')
        paragraph.clear()

    for raw_line in text.split('\n'):
        line = raw_line.strip()
        if not line:
            flush_paragraph()
            continue
        if line.startswith('### '):
            flush_paragraph()
            blocks.append(f'<h3>{_inline_links(line[4:].strip())}</h3>')
            continue
        if line.startswith('## '):
            flush_paragraph()
            blocks.append(f'<h2>{_inline_links(line[3:].strip())}</h2>')
            continue
        paragraph.append(line)

    flush_paragraph()
    return mark_safe('\n'.join(blocks))
