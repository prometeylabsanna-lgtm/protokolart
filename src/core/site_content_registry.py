from dataclasses import dataclass, field


@dataclass(frozen=True)
class FieldGroup:
    title: str
    keys: tuple[str, ...]


@dataclass(frozen=True)
class ContentSection:
    slug: str
    page: str
    title: str
    blocks: tuple[str, ...]
    sidebar_title: str = ''
    sidebar_icon: str = 'edit_note'
    preview_url: str = '/'
    description: str = ''
    visibility_key: str = ''
    field_groups: tuple[FieldGroup, ...] = field(default_factory=tuple)
    admin_model_name: str = ''


CONTENT_SECTIONS: tuple[ContentSection, ...] = (
    ContentSection(
        slug='hero',
        page='home',
        title='Головна — Hero',
        sidebar_title='Hero',
        sidebar_icon='play_circle',
        preview_url='/',
        admin_model_name='homeherosettings',
        visibility_key='hero_section_visible',
        blocks=(
            'hero_eyebrow',
            'hero_title',
            'hero_lead',
            'hero_poster',
            'hero_video',
        ),
        field_groups=(
            FieldGroup('Тексти', ('hero_eyebrow', 'hero_title', 'hero_lead')),
            FieldGroup('Медіа', ('hero_poster', 'hero_video')),
        ),
    ),
    ContentSection(
        slug='advantages',
        page='home',
        title='Головна — Переваги',
        sidebar_title='Переваги',
        sidebar_icon='star',
        preview_url='/',
        admin_model_name='homeadvantagesettings',
        blocks=(
            'advantage_1_title', 'advantage_1_text',
            'advantage_2_title', 'advantage_2_text',
            'advantage_3_title', 'advantage_3_text',
        ),
        field_groups=(
            FieldGroup('Колонка 1', ('advantage_1_title', 'advantage_1_text')),
            FieldGroup('Колонка 2', ('advantage_2_title', 'advantage_2_text')),
            FieldGroup('Колонка 3', ('advantage_3_title', 'advantage_3_text')),
        ),
    ),
    ContentSection(
        slug='directions',
        page='home',
        title='Головна — Три напрями',
        sidebar_title='Напрями',
        sidebar_icon='signpost',
        preview_url='/',
        admin_model_name='homedirectionssettings',
        blocks=(
            'directions_lead',
            'protocol_teaser', 'protocol_image',
            'thanks_teaser', 'thanks_image',
            'institutions_teaser', 'institutions_image',
        ),
        field_groups=(
            FieldGroup('Загальне', ('directions_lead',)),
            FieldGroup('Протокол', ('protocol_teaser', 'protocol_image')),
            FieldGroup('Подяки', ('thanks_teaser', 'thanks_image')),
            FieldGroup('Установи', ('institutions_teaser', 'institutions_image')),
        ),
    ),
    ContentSection(
        slug='hero',
        page='protocol',
        title='Протокол — Hero',
        sidebar_title='Протокол',
        sidebar_icon='gavel',
        preview_url='/storinka_protokol/',
        admin_model_name='protocolherosettings',
        blocks=('hero_title', 'hero_lead', 'hero_image', 'gallery_title'),
    ),
    ContentSection(
        slug='hero',
        page='thanks',
        title='Подяки — Hero',
        sidebar_title='Подяки',
        sidebar_icon='emoji_events',
        preview_url='/storinka_podyaky/',
        admin_model_name='thanksherosettings',
        blocks=('hero_title', 'hero_lead', 'hero_image', 'gallery_title'),
    ),
    ContentSection(
        slug='hero',
        page='institutions',
        title='Установи — Hero',
        sidebar_title='Установи',
        sidebar_icon='apartment',
        preview_url='/storinka_muzei/',
        admin_model_name='institutionsherosettings',
        blocks=('hero_title', 'hero_lead', 'hero_image', 'gallery_title'),
    ),
    ContentSection(
        slug='hero',
        page='hotels',
        title='HoReCa — Hero',
        sidebar_title='HoReCa',
        sidebar_icon='hotel',
        preview_url='/storinka_goteli/',
        admin_model_name='hotelsherosettings',
        blocks=('hero_title', 'hero_lead', 'hero_image', 'gallery_title', 'geo_text'),
    ),
)


def get_section_by_admin_model(model_name: str) -> ContentSection | None:
    for section in CONTENT_SECTIONS:
        if section.admin_model_name == model_name:
            return section
    return None


def get_section(page: str, slug: str) -> ContentSection | None:
    for section in CONTENT_SECTIONS:
        if section.page == page and section.slug == slug:
            return section
    return None


def build_content_sidebar_items() -> list[dict]:
    home_items: list[dict] = []
    page_items: list[dict] = []
    for section in CONTENT_SECTIONS:
        item = {
            'title': section.sidebar_title or section.title,
            'icon': section.sidebar_icon,
            'link': f'/admin/core/{section.admin_model_name}/1/change/',
        }
        if section.page == 'home':
            home_items.append(item)
        else:
            page_items.append(item)
    groups: list[dict] = []
    if home_items:
        groups.append({'title': 'Вміст — Головна', 'separator': True, 'items': home_items})
    if page_items:
        groups.append({'title': 'Вміст — Сторінки', 'separator': True, 'items': page_items})
    return groups
