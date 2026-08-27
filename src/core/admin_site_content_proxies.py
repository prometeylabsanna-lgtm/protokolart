from django.contrib import admin
from unfold.admin import ModelAdmin

from src.core.admin_site_content import SiteContentSectionAdminMixin
from src.core.models import SiteSettings
from src.core.site_content_registry import CONTENT_SECTIONS, ContentSection


class HomeHeroSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'Головна — Hero'
        verbose_name_plural = 'Головна — Hero'


class HomeAdvantageSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'Головна — Переваги'
        verbose_name_plural = 'Головна — Переваги'


class HomeDirectionsSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'Головна — Напрями'
        verbose_name_plural = 'Головна — Напрями'


class ProtocolHeroSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'Протокол — контент'
        verbose_name_plural = 'Протокол — контент'


class ThanksHeroSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'Подяки — контент'
        verbose_name_plural = 'Подяки — контент'


class InstitutionsHeroSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'Установи — контент'
        verbose_name_plural = 'Установи — контент'


class HotelsHeroSettings(SiteSettings):
    class Meta:
        proxy = True
        verbose_name = 'HoReCa — контент'
        verbose_name_plural = 'HoReCa — контент'


PROXY_SECTION_MAP: dict[str, tuple[type, ContentSection]] = {
    'homeherosettings': (HomeHeroSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'homeherosettings')),
    'homeadvantagesettings': (HomeAdvantageSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'homeadvantagesettings')),
    'homedirectionssettings': (HomeDirectionsSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'homedirectionssettings')),
    'protocolherosettings': (ProtocolHeroSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'protocolherosettings')),
    'thanksherosettings': (ThanksHeroSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'thanksherosettings')),
    'institutionsherosettings': (InstitutionsHeroSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'institutionsherosettings')),
    'hotelsherosettings': (HotelsHeroSettings, next(s for s in CONTENT_SECTIONS if s.admin_model_name == 'hotelsherosettings')),
}


def _make_section_admin(content_section: ContentSection) -> type[ModelAdmin]:
    """Bind section via function scope — avoids NameError from `section = section` in class body."""

    class SectionAdmin(SiteContentSectionAdminMixin, ModelAdmin):
        section = content_section

    SectionAdmin.__name__ = f'{content_section.admin_model_name}_admin'
    SectionAdmin.__qualname__ = SectionAdmin.__name__
    return SectionAdmin


def register_site_content_admins(admin_site):
    for _model_name, (model_cls, content_section) in PROXY_SECTION_MAP.items():
        if admin_site.is_registered(model_cls):
            continue
        admin_site.register(model_cls, _make_section_admin(content_section))

