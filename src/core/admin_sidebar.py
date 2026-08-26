from src.core.site_content_registry import build_content_sidebar_items


def build_admin_navigation() -> list:
    return [
        {
            'title': 'Сайт',
            'separator': True,
            'items': [
                {
                    'title': 'Налаштування',
                    'icon': 'settings',
                    'link': '/admin/core/sitesettings/1/change/',
                },
                {
                    'title': 'FAQ',
                    'icon': 'help',
                    'link': '/admin/core/faqitem/',
                },
            ],
        },
        *build_content_sidebar_items(),
        {
            'title': 'Колекції',
            'separator': True,
            'items': [
                {
                    'title': 'Роботи в галереї',
                    'icon': 'photo_library',
                    'link': '/admin/directions/workitem/',
                },
                {
                    'title': 'Відгуки',
                    'icon': 'reviews',
                    'link': '/admin/directions/reviewcard/',
                },
                {
                    'title': 'HoReCa пакети',
                    'icon': 'hotel',
                    'link': '/admin/directions/hotelpackage/',
                },
                {
                    'title': 'HoReCa фото',
                    'icon': 'collections',
                    'link': '/admin/directions/hotelshot/',
                },
            ],
        },
        {
            'title': 'Геолокація',
            'separator': True,
            'items': [
                {
                    'title': 'Регіони',
                    'icon': 'map',
                    'link': '/admin/geo/region/',
                },
                {
                    'title': 'Гео-контексти',
                    'icon': 'location_on',
                    'link': '/admin/geo/geocontext/',
                },
            ],
        },
        {
            'title': 'Маркетинг',
            'separator': True,
            'items': [
                {
                    'title': 'Блог',
                    'icon': 'newspaper',
                    'link': '/admin/blog/blogpost/',
                },
                {
                    'title': 'Заявки',
                    'icon': 'inbox',
                    'link': '/admin/leads/lead/',
                },
            ],
        },
    ]
