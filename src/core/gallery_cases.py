from django.templatetags.static import static


GALLERY_CASES: list[dict] = [
    {
        'slug': 'community-thanks',
        'title_uk': 'Комплект подяк для територіальної громади',
        'title_en': 'Thanks set for a territorial community',
        'description_uk': (
            'Серія з 24 робіт формату A4 для офіційного вручення: єдиний стиль, герб громади, '
            'персональні підписи та номера. Друк прямим методом по дереву, ручна обробка кромки. '
            'Упаковка під транспортування та монтаж у просторі ради.'
        ),
        'description_en': (
            'A series of 24 A4 pieces for an official ceremony: one style, community coat of arms, '
            'personal signatures and numbers. Direct print on wood with hand-finished edges. '
            'Packaging for transport and installation at the council venue.'
        ),
        'quote_uk': '«Отримали саме той рівень, який очікували від офіційного вручення.»',
        'quote_en': '«We got exactly the level we expected from the official ceremony.»',
        'author_uk': 'Відгук замовника · відділ культури',
        'author_en': 'Client review · culture department',
        'image_labels_uk': ['Вручення', 'Деталь друку'],
        'image_labels_en': ['Ceremony', 'Print detail'],
        'image_files': [
            'img/gallery/community-thanks/ceremony.jpg',
            'img/gallery/community-thanks/detail.jpg',
        ],
    },
    {
        'slug': 'museum-series',
        'title_uk': 'Експозиційна серія для музею',
        'title_en': 'Exhibition series for a museum',
        'description_uk': (
            'Дванадцять робіт A3 для постійної експозиції: архівні фото, єдина графічна система, '
            'темні тони деревини під інтер’єр залу. Підготували макети, узгодили монтаж на стіні '
            'і терміни без закриття експозиції для відвідувачів.'
        ),
        'description_en': (
            'Twelve A3 works for a permanent exhibition: archival photos, one graphic system, '
            'wood tones matched to the hall interior. We prepared layouts, aligned wall mounting '
            'and timelines without closing the exhibition to visitors.'
        ),
        'quote_uk': '«Серія зібрала простір — стіни перестали бути просто стінами.»',
        'quote_en': '«The series shaped the space — the walls stopped being just walls.»',
        'author_uk': 'Відгук замовника · музейний заклад',
        'author_en': 'Client review · museum institution',
        'image_labels_uk': ['Зал експозиції', 'Монтаж', 'Формат A3'],
        'image_labels_en': ['Exhibition hall', 'Installation', 'A3 format'],
        'image_files': [
            'img/gallery/museum-series/hall.jpg',
            'img/gallery/museum-series/exhibition.jpg',
            'img/gallery/museum-series/series-grid.jpg',
        ],
    },
    {
        'slug': 'hotel-horeca',
        'title_uk': 'Оформлення рецепції та ресторації готелю',
        'title_en': 'Hotel reception and restaurant branding',
        'description_uk': (
            'Серійне оформлення рецепції, ресторації та коридорів номерного фонду — 36 робіт у '
            'двох форматах. Локальні мотиви, логотип об’єкта, одна палітра для всіх зон. '
            'Доставка поетапно, монтаж узгоджували з адміністрацією готелю.'
        ),
        'description_en': (
            'Serial branding for reception, restaurant and room corridors — 36 pieces in two formats. '
            'Local motifs, property logo, one palette for all zones. Phased delivery; installation '
            'coordinated with hotel management.'
        ),
        'quote_uk': '«Гості одразу розуміють атмосферу місця — це видно з першого кроку в лобі.»',
        'quote_en': '«Guests sense the atmosphere immediately — it shows from the first step in the lobby.»',
        'author_uk': 'Відгук замовника · готельно-ресторанний бізнес',
        'author_en': 'Client review · hotel and restaurant business',
        'image_labels_uk': ['Рецепція'],
        'image_labels_en': ['Reception'],
        'image_files': [
            'img/gallery/hotel-horeca/reception.jpg',
        ],
    },
]


def localized_gallery_cases(lang: str) -> list[dict]:
    use_en = lang.startswith('en')
    suffix = '_en' if use_en else '_uk'
    cases = []
    for raw in GALLERY_CASES:
        labels = raw[f'image_labels{suffix}'] or raw['image_labels_uk']
        files = raw.get('image_files', [])
        slides = []
        for i, label in enumerate(labels):
            file_path = files[i] if i < len(files) else ''
            src = static(file_path) if file_path else ''
            slides.append({'label': label, 'src': src})
        cases.append({
            'slug': raw['slug'],
            'title': raw[f'title{suffix}'] or raw['title_uk'],
            'description': raw[f'description{suffix}'] or raw['description_uk'],
            'quote': raw[f'quote{suffix}'] or raw['quote_uk'],
            'author': raw[f'author{suffix}'] or raw['author_uk'],
            'slides': slides,
            'image_labels': labels,
        })
    return cases
