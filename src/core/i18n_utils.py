from django.utils import translation


def localized_field(obj, field_base: str) -> str:
    lang = translation.get_language() or 'uk'
    if lang.startswith('en'):
        value = getattr(obj, f'{field_base}_en', '')
        if value:
            return value
    return getattr(obj, f'{field_base}_uk', '')
