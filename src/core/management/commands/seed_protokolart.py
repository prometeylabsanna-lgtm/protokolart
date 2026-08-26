from django.core.management.base import BaseCommand
from django.utils import timezone

from src.blog.models import BlogPost
from src.core.block_defaults import BLOCK_META, ensure_block
from src.core.models import FAQItem, SiteSettings
from src.directions.models import DirectionSlug, HotelPackage, HotelShot, ReviewCard, WorkItem
from src.geo.models import GeoContext, Region


class Command(BaseCommand):
    help = 'Ідемпотентний seed контенту ProtokolArt'

    def handle(self, *args, **options):
        self._seed_settings()
        self._seed_regions()
        self._seed_blocks()
        self._seed_faq()
        self._seed_works()
        self._seed_reviews()
        self._seed_hotels()
        self._seed_blog()
        self.stdout.write(self.style.SUCCESS('seed_protokolart: done'))

    def _seed_settings(self):
        SiteSettings.objects.get_or_create(
            pk=1,
            defaults={
                'phone': '+380 (00) 000-00-00',
                'email': 'hello@protokolart.com.ua',
                'address_uk': '[адреса майстерні]',
                'address_en': '[workshop address]',
                'default_city_uk': 'Україна',
                'default_city_en': 'Ukraine',
            },
        )

    def _seed_regions(self):
        regions = [
            ('default', 'Україна', 'Ukraine', 0),
            ('kyiv', 'Київ та область', 'Kyiv region', 1),
            ('lviv', 'Львів та область', 'Lviv region', 2),
            ('kharkiv', 'Харків та область', 'Kharkiv region', 3),
            ('odesa', 'Одеса та область', 'Odesa region', 4),
        ]
        for code, name_uk, name_en, order in regions:
            region, _ = Region.objects.get_or_create(
                code=code,
                defaults={'name_uk': name_uk, 'name_en': name_en, 'sort_order': order},
            )
            for page_key, headline_uk, body_uk in GEO_PAGES:
                GeoContext.objects.get_or_create(
                    region=region,
                    page_key=page_key,
                    defaults={
                        'headline_uk': headline_uk.format(city=name_uk),
                        'headline_en': f'Projects near {name_en}',
                        'body_uk': body_uk.format(city=name_uk),
                        'body_en': f'We show examples and delivery terms for {name_en}.',
                    },
                )

    def _seed_blocks(self):
        for page, key in BLOCK_META:
            ensure_block(page, key)

    def _seed_faq(self):
        for idx, (q, a) in enumerate(FAQS, start=1):
            FAQItem.objects.get_or_create(question_uk=q, defaults={'answer_uk': a, 'sort_order': idx})

    def _seed_works(self):
        for direction, items in WORKS.items():
            for idx, label in enumerate(items, start=1):
                WorkItem.objects.get_or_create(
                    direction=direction,
                    label_uk=label,
                    defaults={'sort_order': idx},
                )

    def _seed_reviews(self):
        for item in REVIEWS:
            ReviewCard.objects.get_or_create(
                direction=item['direction'],
                author_uk=item['author_uk'],
                defaults={
                    'title_uk': item.get('title_uk', ''),
                    'description_uk': item.get('description_uk', ''),
                    'quote_uk': item['quote_uk'],
                    'sort_order': item.get('sort_order', 0),
                },
            )

    def _seed_hotels(self):
        for idx, (title, desc) in enumerate(HOTEL_PACKAGES, start=1):
            HotelPackage.objects.get_or_create(title_uk=title, defaults={'description_uk': desc, 'sort_order': idx})
        for idx, label in enumerate(HOTEL_SHOTS, start=1):
            HotelShot.objects.get_or_create(label_uk=label, defaults={'sort_order': idx})

    def _seed_blog(self):
        now = timezone.now()
        for item in BLOG_POSTS:
            BlogPost.objects.get_or_create(
                slug_uk=item['slug_uk'],
                defaults={
                    'slug_en': item.get('slug_en') or None,
                    'title_uk': item['title_uk'],
                    'title_en': item.get('title_en', ''),
                    'category_label_uk': item['category_uk'],
                    'category_label_en': item.get('category_en', ''),
                    'lead_uk': item['lead_uk'],
                    'lead_en': item.get('lead_en', ''),
                    'body_uk': item['body_uk'],
                    'body_en': item.get('body_en', ''),
                    'meta_title_uk': item['title_uk'],
                    'meta_description_uk': item['lead_uk'],
                    'is_published': True,
                    'published_at': now,
                },
            )


GEO_PAGES = [
    ('home', 'Приклади робіт для {city}', 'Покажемо кейси та терміни доставки для {city}.'),
    ('protocol', 'Протокольні проєкти — {city}', 'Роботи для установ {city} та доставка у регіон.'),
    ('thanks', 'Подяки та грамоти — {city}', 'Підберемо приклади подяк поблизу {city}.'),
    ('institutions', 'Установи та бізнес — {city}', 'Реалізовані проєкти в {city}.'),
    ('hotels', 'HoReCa — {city}', 'Покажемо обʼєкти поблизу {city} та логістику.'),
    ('blog', 'Майстерня — {city}', 'Терміни доставки для {city}.'),
]

FAQS = [
    ('Чим прямий друк відрізняється від наклейки?', 'Фарба входить у верхній шар деревини разом із її текстурою.'),
    ('Які формати доступні?', 'A4 та A3 — єдиний стандарт для комплектів і серій.'),
    ('Скільки часу займає виготовлення тиражу?', 'Орієнтир для серії до 25 робіт — 7–10 робочих днів.'),
    ('Чи можна додати логотип або айдентику установи?', 'Так — логотип, герб, підпис і печатку розміщуємо в єдиній сітці.'),
]

WORKS = {
    DirectionSlug.PROTOCOL: ['Нагородний комплект', 'Відзнака громади', 'Серія A4', 'Персональний підпис'],
    DirectionSlug.THANKS: ['Подяка A4', 'Грамота A3', 'Відзнака до дати', 'Подарунковий варіант'],
    DirectionSlug.INSTITUTIONS: ['Музеї', 'Освіта', 'Адмінустанови', 'HoReCa', 'Офіси'],
}

REVIEWS = [
    {
        'direction': DirectionSlug.HOME,
        'title_uk': 'Комплект подяк для громади',
        'description_uk': 'Серія з 24 робіт формату A4, єдине оформлення, персональні підписи.',
        'quote_uk': '«Отримали саме той рівень, який очікували від офіційного вручення.»',
        'author_uk': 'Замовник · відділ культури',
    },
    {
        'direction': DirectionSlug.PROTOCOL,
        'quote_uk': '«Комплект виглядав доречно на офіційному врученні.»',
        'author_uk': 'Замовник · міська рада',
    },
    {
        'direction': DirectionSlug.THANKS,
        'quote_uk': '«Люди тримали роботи в руках і питали, де таке роблять.»',
        'author_uk': 'Замовник · громадська організація',
    },
    {
        'direction': DirectionSlug.INSTITUTIONS,
        'quote_uk': '«Серія на 18 робіт зібрала простір — стіни перестали бути просто стінами.»',
        'author_uk': 'Замовник · освітній заклад',
    },
]

HOTEL_PACKAGES = [
    ('Пакет «Номерний фонд»', 'від 20 робіт · A4/A3 · єдина серія'),
    ('Пакет «Ресторація»', 'від 10 робіт · авторський сюжет'),
    ('Пакет «Рецепція та зони»', 'індивідуальний формат'),
    ('Брендування інтерʼєру', 'логотип, айдентика обʼєкта'),
]

HOTEL_SHOTS = ['Колиба · Карпати', 'Готель · лобі', 'Номерний фонд', 'Ресторація', 'Рецепція', 'SPA-зона']

BLOG_POSTS = [
    {
        'slug_uk': 'pryamyi-druk-po-derevu',
        'slug_en': 'direct-print-on-wood',
        'category_uk': 'Технологія',
        'title_uk': 'Чому прямий друк по дереву тримає колір роками',
        'title_en': 'Why direct print on wood keeps color for years',
        'lead_uk': 'Що відбувається із зображенням у перші години після друку і чому підготовка поверхні важливіша за сам сюжет.',
        'body_uk': 'Перед друком щит проходить дві стадії шліфування. Фарба входить у верхній шар деревини разом із текстурою.\n\nA4 і A3 — не випадковий вибір. Ці формати тримають масштаб офіційного тексту і дозволяють збирати серії, де всі роботи виглядають як один комплект.',
    },
    {
        'slug_uk': 'nagorodnyi-komplekt-dlya-gromady',
        'category_uk': 'Протокол',
        'title_uk': 'Як зібрати нагородний комплект для громади',
        'lead_uk': 'Сітка тексту, місце під підпис і печатку, послідовність вручення — практичний розбір.',
        'body_uk': 'Єдине оформлення, персональні підписи та однакова кромка — база протокольного комплекту для серії подій.',
    },
    {
        'slug_uk': 'dub-yasen-vilha',
        'category_uk': 'Матеріал',
        'title_uk': 'Дуб, ясен, вільха: як порода змінює тон роботи',
        'lead_uk': 'Одне зображення на трьох різних щитах виглядає як три різні роботи.',
        'body_uk': 'Порода деревини впливає на теплоту, контраст і глибину зображення. Підбираємо матеріал під задачу та інтерʼєр.',
    },
    {
        'slug_uk': 'seriya-dlya-gotelu',
        'category_uk': 'Інтерʼєр',
        'title_uk': 'Серія робіт для готельного номерного фонду',
        'lead_uk': 'Скільки робіт потрібно на поверх і як не перетворити серію на повторення.',
        'body_uk': 'Серійне оформлення номерів вимагає єдиної сітки, але різноманітних сюжетів у межах одного стилю.',
    },
    {
        'slug_uk': 'shlifuvannya-u-dva-prohody',
        'category_uk': 'Майстерня',
        'title_uk': 'Шліфування у два проходи: що це дає',
        'lead_uk': 'Технічна нотатка про те, як вирівнюється прийом фарби на мʼяких і щільних ділянках волокна.',
        'body_uk': 'Перший прохід знімає ворс, другий вирівнює структуру для рівномірного прийому фарби.',
    },
    {
        'slug_uk': 'a4-chi-a3',
        'category_uk': 'Формати',
        'title_uk': 'A4 чи A3: як вибрати під подію',
        'lead_uk': 'Коротка логіка вибору формату залежно від кількості вручень і розміру приміщення.',
        'body_uk': 'A4 — для персональних вручень і компактних серій. A3 — коли потрібен масштаб і наочність на відстані.',
    },
]
