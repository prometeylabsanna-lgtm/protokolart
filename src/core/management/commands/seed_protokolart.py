from django.core.management.base import BaseCommand
from django.utils import timezone

from src.blog.bodies import ARTICLE_BODIES_UK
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
        self._seed_gallery_titles()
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
        default_region = Region.objects.filter(code='default').first()
        for direction, items in WORKS.items():
            if direction in (
                DirectionSlug.PROTOCOL,
                DirectionSlug.THANKS,
                DirectionSlug.INSTITUTIONS,
                DirectionSlug.HOTELS,
            ):
                continue
            for idx, label in enumerate(items, start=1):
                WorkItem.objects.update_or_create(
                    direction=direction,
                    region=default_region,
                    label_uk=label,
                    defaults={'sort_order': idx},
                )
        self._seed_protocol_works()
        self._seed_thanks_works()
        self._seed_institutions_works()
        self._seed_hotels_works()

    def _seed_protocol_works(self):
        WorkItem.objects.filter(direction=DirectionSlug.PROTOCOL, region__isnull=True).delete()
        for region_code, items in REGION_PROTOCOL_WORKS.items():
            region = Region.objects.get(code=region_code)
            for idx, (label, static_image) in enumerate(items, start=1):
                WorkItem.objects.update_or_create(
                    direction=DirectionSlug.PROTOCOL,
                    region=region,
                    sort_order=idx,
                    defaults={
                        'label_uk': label,
                        'static_image': static_image,
                    },
                )

    def _seed_thanks_works(self):
        default_region = Region.objects.filter(code='default').first()
        WorkItem.objects.filter(direction=DirectionSlug.THANKS).delete()
        for idx, (label, static_image) in enumerate(THANKS_WORKS, start=1):
            WorkItem.objects.create(
                direction=DirectionSlug.THANKS,
                region=default_region,
                label_uk=label,
                static_image=static_image,
                sort_order=idx,
            )

    def _seed_institutions_works(self):
        default_region = Region.objects.filter(code='default').first()
        WorkItem.objects.filter(direction=DirectionSlug.INSTITUTIONS).delete()
        for idx, (label, static_image) in enumerate(INSTITUTIONS_WORKS, start=1):
            WorkItem.objects.create(
                direction=DirectionSlug.INSTITUTIONS,
                region=default_region,
                label_uk=label,
                static_image=static_image,
                sort_order=idx,
            )

    def _seed_hotels_works(self):
        default_region = Region.objects.filter(code='default').first()
        WorkItem.objects.filter(direction=DirectionSlug.HOTELS).delete()
        for idx, (label, static_image) in enumerate(HOTELS_WORKS, start=1):
            WorkItem.objects.create(
                direction=DirectionSlug.HOTELS,
                region=default_region,
                label_uk=label,
                static_image=static_image,
                sort_order=idx,
            )

    def _seed_gallery_titles(self):
        for page in ('protocol', 'thanks', 'institutions', 'hotels'):
            block = ensure_block(page, 'gallery_title')
            block.text_uk = 'Приклади робіт'
            block.text_en = 'Work examples'
            block.save(update_fields=['text_uk', 'text_en'])

    def _seed_reviews(self):
        for item in REVIEWS:
            if item['direction'] == DirectionSlug.PROTOCOL:
                continue
            ReviewCard.objects.update_or_create(
                direction=item['direction'],
                region=None,
                author_uk=item['author_uk'],
                defaults={
                    'title_uk': item.get('title_uk', ''),
                    'title_en': item.get('title_en', ''),
                    'description_uk': item.get('description_uk', ''),
                    'description_en': item.get('description_en', ''),
                    'quote_uk': item['quote_uk'],
                    'quote_en': item.get('quote_en', ''),
                    'static_image': item.get('static_image', ''),
                    'sort_order': item.get('sort_order', 0),
                },
            )
        self._seed_protocol_reviews()

    def _seed_protocol_reviews(self):
        ReviewCard.objects.filter(direction=DirectionSlug.PROTOCOL, region__isnull=True).delete()
        for region_code, item in REGION_PROTOCOL_REVIEWS.items():
            region = Region.objects.get(code=region_code)
            ReviewCard.objects.update_or_create(
                direction=DirectionSlug.PROTOCOL,
                region=region,
                defaults={
                    'title_uk': item.get('title_uk', ''),
                    'title_en': item.get('title_en', ''),
                    'description_uk': item.get('description_uk', ''),
                    'description_en': item.get('description_en', ''),
                    'quote_uk': item['quote_uk'],
                    'quote_en': item.get('quote_en', ''),
                    'author_uk': item['author_uk'],
                    'author_en': item.get('author_en', ''),
                    'static_image': item.get('static_image', ''),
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
            body_uk = ARTICLE_BODIES_UK.get(item['slug_uk'], item['body_uk'])
            post, created = BlogPost.objects.get_or_create(
                slug_uk=item['slug_uk'],
                defaults={
                    'slug_en': item.get('slug_en') or None,
                    'title_uk': item['title_uk'],
                    'title_en': item.get('title_en', ''),
                    'category_label_uk': item['category_uk'],
                    'category_label_en': item.get('category_en', ''),
                    'lead_uk': item['lead_uk'],
                    'lead_en': item.get('lead_en', ''),
                    'body_uk': body_uk,
                    'body_en': item.get('body_en', ''),
                    'meta_title_uk': item['title_uk'],
                    'meta_description_uk': item['lead_uk'],
                    'is_published': True,
                    'published_at': now,
                },
            )
            if not created:
                post.body_uk = body_uk
                post.lead_uk = item['lead_uk']
                post.meta_description_uk = item['lead_uk']
                post.is_published = True
                if not post.published_at:
                    post.published_at = now
                post.save(
                    update_fields=[
                        'body_uk',
                        'lead_uk',
                        'meta_description_uk',
                        'is_published',
                        'published_at',
                    ]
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
    DirectionSlug.PROTOCOL: [],
    DirectionSlug.THANKS: [],
    DirectionSlug.INSTITUTIONS: ['Музеї', 'Освіта', 'Адмінустанови', 'HoReCa', 'Офіси'],
    DirectionSlug.HOTELS: [
        'Колиба · Карпати',
        'Готель · лобі',
        'Номерний фонд',
        'Ресторація',
        'Рецепція',
    ],
}

THANKS_WORKS = [
    ('Галич 1125 років', 'images/thanks-works/work-1.jpg'),
    ('Галич · міська рада', 'images/thanks-works/work-2.jpg'),
]

INSTITUTIONS_WORKS = [
    ('Етнографічна експозиція', 'images/institutions-works/work-1.jpg'),
    ('Ходорів · історична серія', 'images/institutions-works/work-2.jpg'),
    ('Архівні краєвиди', 'images/institutions-works/work-3.jpg'),
]

HOTELS_WORKS = [
    ('Верховина · 600 років', 'images/hotels-works/work-1.jpg'),
    ('Галич 1125', 'images/hotels-works/work-2.jpg'),
]

PROTOCOL_WORK_LABELS = [
    'Нагородний комплект',
    'Відзнака громади',
    'Серія A4',
    'Персональний підпис',
    'Герб та символіка',
]

REGION_PROTOCOL_WORKS = {
    'kyiv': [
        ('Нагородний комплект', 'images/protocol-works/work-1.jpg'),
        ('Відзнака громади', 'images/protocol-works/work-2.jpg'),
        ('Серія A4', ''),
        ('Персональний підпис', ''),
        ('Герб та символіка', ''),
    ],
    'lviv': [(label, '') for label in PROTOCOL_WORK_LABELS],
    'kharkiv': [(label, '') for label in PROTOCOL_WORK_LABELS],
    'odesa': [(label, '') for label in PROTOCOL_WORK_LABELS],
    'default': [(label, '') for label in PROTOCOL_WORK_LABELS],
}

REGION_PROTOCOL_REVIEWS = {
    'kyiv': {
        'description_uk': (
            'Замовили повний нагородний комплект для офіційного вручення — від макета до упаковки. '
            'Узгодили символіку, формати A4 та терміни доставки до дня засідання.'
        ),
        'description_en': (
            'We ordered a full award set for an official ceremony — from layout to packaging. '
            'We aligned symbols, A4 formats and delivery dates before the council meeting.'
        ),
        'quote_uk': (
            '«Комплект виглядав доречно на офіційному врученні. Якість друку по дереву відчувалась '
            'одразу — гості запитували, де таке роблять.»'
        ),
        'quote_en': (
            '«The set looked appropriate at the official ceremony. The quality of direct print on wood '
            'was obvious — guests asked where such work is made.»'
        ),
        'author_uk': 'Замовник · міська рада',
        'author_en': 'Client · city council',
        'static_image': 'images/direction-review.jpg',
    },
    'lviv': {
        'description_uk': (
            'Підготували протокольну серію для установи Львівщини — узгодили герб, формат A4 '
            'та упаковку під офіційне вручення.'
        ),
        'quote_uk': '«Роботи виглядали доречно на урочистому засіданні — формат і символіка збіглись із регламентом.»',
        'author_uk': 'Замовник · міська рада',
        'static_image': 'images/direction-review.jpg',
    },
    'kharkiv': {
        'description_uk': (
            'Виготовили нагородний комплект для установи Харківщини — від макета до готових робіт '
            'на дереві з прямим друком.'
        ),
        'quote_uk': '«Комплект прийняли без зауважень — якість друку і кромки на рівні очікувань.»',
        'author_uk': 'Замовник · державна установа',
        'static_image': 'images/direction-review.jpg',
    },
    'odesa': {
        'description_uk': (
            'Зробили протокольну серію для установи Одеської області — підібрали формати, '
            'тираж і терміни доставки до заходу.'
        ),
        'quote_uk': '«На врученні роботи виглядали акуратно і офіційно — саме те, що потрібно для протоколу.»',
        'author_uk': 'Замовник · міська рада',
        'static_image': 'images/direction-review.jpg',
    },
    'default': {
        'description_uk': (
            'Замовили протокольний комплект для офіційного вручення — узгодили макет, формати A4/A3 '
            'та терміни виготовлення.'
        ),
        'quote_uk': '«Комплект виглядав доречно на офіційному врученні.»',
        'author_uk': 'Замовник · державна установа',
        'static_image': 'images/direction-review.jpg',
    },
}

REVIEWS = [
    {
        'direction': DirectionSlug.HOME,
        'title_uk': 'Реальні проєкти та відгуки',
        'title_en': 'Real projects and reviews',
        'description_uk': (
            'Тут можна подивитися фото справжніх замовлень — протокольні комплекти, подяки, '
            'серії для установ і бізнесу. Ми показуємо роботи після друку, упаковки та монтажу, '
            'а не лише макети на екрані. Нижче — відгуки клієнтів, з якими пройшли весь шлях '
            'від ідеї до вручення.'
        ),
        'description_en': (
            'Browse photos of real orders — protocol sets, thanks and awards, series for '
            'institutions and business. We show finished work after printing, packaging and '
            'installation, not just on-screen layouts. Below are reviews from clients we '
            'guided from first idea to delivery.'
        ),
        'quote_uk': '«Отримали саме той рівень, який очікували від офіційного вручення.»',
        'quote_en': '«We got exactly the level we expected from the official ceremony.»',
        'author_uk': 'Відгук замовника · офіційне вручення',
        'author_en': 'Client review · official ceremony',
    },
    {
        'direction': DirectionSlug.THANKS,
        'title_uk': 'Подяки для вручення',
        'title_en': 'Thanks for ceremonies',
        'description_uk': (
            'Зробили іменні подяки та грамоти під подію — єдиний стиль серії, '
            'прямий друк на дереві, упаковка до дня вручення.'
        ),
        'description_en': (
            'We made named thanks and diplomas for the event — one series style, '
            'direct print on wood, packed before the ceremony day.'
        ),
        'quote_uk': '«Люди тримали роботи в руках і питали, де таке роблять.»',
        'quote_en': '«People held the pieces and asked where such work is made.»',
        'author_uk': 'Замовник · громадська організація',
        'author_en': 'Client · NGO',
        'static_image': 'images/direction-review.jpg',
    },
    {
        'direction': DirectionSlug.INSTITUTIONS,
        'title_uk': 'Серія для установи',
        'title_en': 'Series for an institution',
        'description_uk': (
            'Підготували серію робіт для простору установи — узгодили сюжети, '
            'формати A4/A3 та розміщення на стінах.'
        ),
        'description_en': (
            'We prepared a series for an institutional space — aligned subjects, '
            'A4/A3 formats and wall placement.'
        ),
        'quote_uk': '«Серія на 18 робіт зібрала простір — стіни перестали бути просто стінами.»',
        'quote_en': '«A series of 18 pieces gathered the space — walls stopped being just walls.»',
        'author_uk': 'Замовник · освітній заклад',
        'author_en': 'Client · education venue',
        'static_image': 'images/direction-review.jpg',
    },
    {
        'direction': DirectionSlug.HOTELS,
        'title_uk': 'Оформлення готельного простору',
        'title_en': 'Hotel interior series',
        'description_uk': (
            'Зібрали серію для номерного фонду та зон рецепції — єдина стилістика, '
            'оптові умови та поетапна доставка на обʼєкт.'
        ),
        'description_en': (
            'We built a series for guest rooms and reception zones — one visual style, '
            'wholesale terms and staged delivery to the venue.'
        ),
        'quote_uk': '«Серія виглядає цілісно в номерах і в лобі — гості помічають одразу.»',
        'quote_en': '«The series feels consistent in rooms and lobby — guests notice it right away.»',
        'author_uk': 'Замовник · готельно-ресторанний бізнес',
        'author_en': 'Client · hospitality',
        'static_image': 'images/direction-review.jpg',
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
