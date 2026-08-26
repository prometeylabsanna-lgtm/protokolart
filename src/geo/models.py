from django.db import models
from django.utils.translation import gettext_lazy as _


class Region(models.Model):
    code = models.SlugField(max_length=64, unique=True)
    name_uk = models.CharField(max_length=120)
    name_en = models.CharField(max_length=120, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'name_uk']
        verbose_name = _('Регіон')
        verbose_name_plural = _('Регіони')

    def __str__(self) -> str:
        return self.name_uk

    def get_display_name(self) -> str:
        from src.core.i18n_utils import localized_field

        return localized_field(self, 'name')


class GeoContext(models.Model):
    class PageKey(models.TextChoices):
        HOME = 'home', _('Вітрина')
        PROTOCOL = 'protocol', _('Протокол')
        THANKS = 'thanks', _('Подяки')
        INSTITUTIONS = 'institutions', _('Установи')
        HOTELS = 'hotels', _('Готелі')
        BLOG = 'blog', _('Блог')

    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='contexts')
    page_key = models.CharField(max_length=32, choices=PageKey.choices)
    headline_uk = models.CharField(max_length=255)
    headline_en = models.CharField(max_length=255, blank=True)
    body_uk = models.TextField(blank=True)
    body_en = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['region', 'page_key'],
                name='unique_region_page',
            ),
        ]
        verbose_name = _('Гео-контекст')
        verbose_name_plural = _('Гео-контексти')

    def __str__(self) -> str:
        return f'{self.region.code} · {self.page_key}'
