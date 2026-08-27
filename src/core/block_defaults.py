from src.core.models import SiteBlock

BLOCK_META: dict[tuple[str, str], dict] = {
    ('home', 'hero_eyebrow'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Eyebrow'},
    ('home', 'hero_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок'},
    ('home', 'hero_lead'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Підзаголовок', 'multiline': True},
    ('home', 'hero_poster'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Poster / fallback'},
    ('home', 'hero_video'): {'block_type': SiteBlock.BlockType.URL, 'label': 'URL відео (mp4)'},
    ('home', 'hero_section_visible'): {'block_type': SiteBlock.BlockType.VISIBILITY, 'label': 'Hero видимий'},
    ('home', 'directions_lead'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Lead блоку напрямів', 'multiline': True},
    ('home', 'protocol_teaser'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Teaser протокол', 'multiline': True},
    ('home', 'thanks_teaser'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Teaser подяки', 'multiline': True},
    ('home', 'institutions_teaser'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Teaser установи', 'multiline': True},
    ('home', 'protocol_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Фото протокол'},
    ('home', 'thanks_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Фото подяки'},
    ('home', 'institutions_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Фото установи'},
    ('home', 'advantage_1_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Перевага 1 — заголовок'},
    ('home', 'advantage_1_text'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Перевага 1 — текст', 'multiline': True},
    ('home', 'advantage_2_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Перевага 2 — заголовок'},
    ('home', 'advantage_2_text'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Перевага 2 — текст', 'multiline': True},
    ('home', 'advantage_3_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Перевага 3 — заголовок'},
    ('home', 'advantage_3_text'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Перевага 3 — текст', 'multiline': True},
    ('protocol', 'hero_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок'},
    ('protocol', 'hero_lead'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Підзаголовок', 'multiline': True},
    ('protocol', 'hero_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Hero зображення'},
    ('protocol', 'gallery_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок галереї'},
    ('thanks', 'hero_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок'},
    ('thanks', 'hero_lead'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Підзаголовок', 'multiline': True},
    ('thanks', 'hero_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Hero зображення'},
    ('thanks', 'gallery_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок галереї'},
    ('institutions', 'hero_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок'},
    ('institutions', 'hero_lead'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Підзаголовок', 'multiline': True},
    ('institutions', 'hero_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Hero зображення'},
    ('institutions', 'gallery_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок галереї'},
    ('hotels', 'hero_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок'},
    ('hotels', 'hero_lead'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Підзаголовок', 'multiline': True},
    ('hotels', 'hero_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Hero зображення'},
    ('hotels', 'gallery_title'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Заголовок галереї'},
    ('hotels', 'geo_text'): {'block_type': SiteBlock.BlockType.TEXT, 'label': 'Гео-текст', 'multiline': True},
    ('global', 'footer_image'): {'block_type': SiteBlock.BlockType.IMAGE, 'label': 'Фото майстерні (футер)'},
}

DEFAULT_TEXT: dict[tuple[str, str], dict[str, str]] = {
    ('home', 'hero_eyebrow'): {'uk': 'Прямий друк · A4 / A3', 'en': 'Direct print · A4 / A3'},
    ('home', 'hero_title'): {'uk': 'ПроТокол Арт', 'en': 'ProTokol Art'},
    ('home', 'hero_lead'): {
        'uk': 'Дизайнерські картини на дереві. Офіційний протокол, подяки та відзнаки, оформлення установ і бізнесу.',
        'en': 'Designer wood prints for protocol, awards and interiors.',
    },
    ('home', 'directions_lead'): {
        'uk': 'Кожен напрям має власні формати, тиражі та терміни. Розрахунок робимо під конкретне завдання.',
        'en': 'Each direction has its own formats, runs and timelines.',
    },
    ('home', 'advantage_1_title'): {'uk': 'Прямий друк по дереву', 'en': 'Direct print on wood'},
    ('home', 'advantage_1_text'): {
        'uk': 'Зображення входить у структуру деревини — без плівок і наклейок.',
        'en': 'The image becomes part of the wood structure.',
    },
    ('home', 'advantage_2_title'): {'uk': 'Формати A4 та A3', 'en': 'A4 and A3 formats'},
    ('home', 'advantage_2_text'): {
        'uk': 'Єдиний стандарт для комплектів і серій будь-якого тиражу.',
        'en': 'One standard for sets and series of any run size.',
    },
    ('home', 'advantage_3_title'): {'uk': 'Ручне доопрацювання', 'en': 'Hand finishing'},
    ('home', 'advantage_3_text'): {
        'uk': 'Шліфування, кромка, олія — кожна робота проходить майстерню.',
        'en': 'Sanding, edge work, oil — every piece is finished by hand.',
    },
    ('home', 'protocol_teaser'): {
        'uk': (
            'Робимо картини для територіальних громад і державних установ: протокольні комплекти, '
            'символіка, герби та нагородні серії. Підбираємо формати A4 і A3 під ваш регламент, '
            'тираж і терміни вручення. Зображення наносимо прямим друком по дереву — без плівок '
            'і наклейок, з ручним доопрацюванням у майстерні. Готуємо макет безкоштовно та '
            'узгоджуємо кожну деталь до запуску в роботу.'
        ),
        'en': (
            'We create wood prints for communities and public institutions: protocol sets, '
            'symbols, coats of arms and award series. We match A4 and A3 formats to your '
            'regulations, print run and ceremony dates. Images are applied by direct print on '
            'wood — no films or stickers, with hand finishing in our workshop. We prepare the '
            'layout free of charge and approve every detail before production starts.'
        ),
    },
    ('home', 'thanks_teaser'): {
        'uk': (
            'Робимо іменні подяки, грамоти та відзнаки під конкретну подію, ювілей чи церемонію '
            'вручення. Узгоджуємо єдиний стиль серії — від макета до готового комплекту на дереві. '
            'Формати A4 і A3, прямий друк, ручна обробка кромки та оліювання. Підкажемо тираж, '
            'упаковку та терміни, щоб усе було готове до дня заходу.'
        ),
        'en': (
            'We produce personalized thanks, diplomas and awards for a specific event, anniversary '
            'or award ceremony. We align one consistent series style — from layout to the finished '
            'wood set. A4 and A3 formats, direct print, hand edge work and oil finishing. We advise '
            'on quantity, packaging and timelines so everything is ready for the event day.'
        ),
    },
    ('home', 'institutions_teaser'): {
        'uk': 'Єдиний візуальний стиль простору — від експозиції до рецепції. Підбираємо формати, тираж і монтаж під ваш інтер’єр.',
        'en': 'One visual style for the space — from exhibition to reception. We match formats, runs and mounting to your interior.',
    },
    ('protocol', 'hero_title'): {'uk': 'Офіційний протокол', 'en': 'Official protocol'},
    ('protocol', 'hero_lead'): {
        'uk': 'Нагородні та протокольні комплекти для громад, ОТГ і державних установ.',
        'en': 'Award sets for communities and public institutions.',
    },
    ('protocol', 'gallery_title'): {'uk': 'Приклади робіт', 'en': 'Work examples'},
    ('thanks', 'hero_title'): {'uk': 'Подяки та грамоти', 'en': 'Thanks and diplomas'},
    ('thanks', 'hero_lead'): {
        'uk': 'Подяки, грамоти та відзнаки з індивідуальним оформленням.',
        'en': 'Custom thanks and awards for events.',
    },
    ('thanks', 'gallery_title'): {'uk': 'Приклади робіт', 'en': 'Work examples'},
    ('institutions', 'hero_title'): {'uk': 'Установи та бізнес', 'en': 'Institutions and business'},
    ('institutions', 'hero_lead'): {
        'uk': 'Музеї, освіта, адміністративні установи, HoReCa та офіси.',
        'en': 'Interior series for public and business spaces.',
    },
    ('institutions', 'gallery_title'): {'uk': 'Приклади робіт', 'en': 'Work examples'},
    ('hotels', 'hero_title'): {'uk': 'Для готелів та колиб', 'en': 'For hotels and lodges'},
    ('hotels', 'hero_lead'): {
        'uk': 'Серійне оформлення номерів, ресторацій і зон рецепції. Оптові умови.',
        'en': 'Serial room branding packages and wholesale terms.',
    },
    ('hotels', 'gallery_title'): {'uk': 'Приклади робіт', 'en': 'Work examples'},
    ('hotels', 'geo_text'): {
        'uk': 'Покажемо обʼєкти поблизу та розрахуємо логістику до вашої локації.',
        'en': 'We show nearby projects and estimate delivery logistics.',
    },
}


def block_field_name(page: str, key: str, suffix: str) -> str:
    return f'block__{page}__{key}__{suffix}'


def parse_block_field(name: str) -> tuple[str, str, str] | None:
    if not name.startswith('block__'):
        return None
    parts = name.split('__')
    if len(parts) != 4:
        return None
    return parts[1], parts[2], parts[3]


def get_block_meta(page: str, key: str) -> dict:
    return BLOCK_META.get((page, key), {'block_type': SiteBlock.BlockType.TEXT, 'label': key})


def ensure_block(page: str, key: str) -> SiteBlock:
    meta = get_block_meta(page, key)
    defaults = {
        'block_type': meta['block_type'],
        'is_visible': True,
    }
    texts = DEFAULT_TEXT.get((page, key))
    if texts:
        defaults['text_uk'] = texts.get('uk', '')
        defaults['text_en'] = texts.get('en', '')
    block, created = SiteBlock.objects.get_or_create(page=page, key=key, defaults=defaults)
    if created and block.block_type == SiteBlock.BlockType.VISIBILITY:
        block.is_visible = True
        block.save(update_fields=['is_visible'])
    return block
