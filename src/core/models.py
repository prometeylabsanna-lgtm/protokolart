from django.db import models
from django.utils.translation import gettext_lazy as _


class SiteSettings(models.Model):
    phone = models.CharField(_('Телефон'), max_length=32, blank=True)
    email = models.EmailField(_('Email'), blank=True)
    address_uk = models.CharField(_('Адреса (UA)'), max_length=255, blank=True)
    address_en = models.CharField(_('Адреса (EN)'), max_length=255, blank=True)
    brand_name_uk = models.CharField(_('Назва бренду (UA)'), max_length=120, default='ПроТокол Арт')
    brand_name_en = models.CharField(_('Назва бренду (EN)'), max_length=120, default='ProTokol Art')
    domain = models.CharField(_('Домен'), max_length=120, default='protokolart.com.ua')
    default_city_uk = models.CharField(_('Місто за замовч. (UA)'), max_length=80, default='Україна')
    default_city_en = models.CharField(_('Місто за замовч. (EN)'), max_length=80, default='Ukraine')
    gtm_container_id = models.CharField(_('GTM ID'), max_length=32, blank=True)
    meta_pixel_id = models.CharField(_('Meta Pixel ID'), max_length=32, blank=True)
    footer_cta_title_uk = models.CharField(max_length=255, blank=True)
    footer_cta_title_en = models.CharField(max_length=255, blank=True)
    footer_cta_text_uk = models.TextField(blank=True)
    footer_cta_text_en = models.TextField(blank=True)

    class Meta:
        verbose_name = _('Налаштування сайту')
        verbose_name_plural = _('Налаштування сайту')

    def __str__(self) -> str:
        return 'Site settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'SiteSettings':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def get_default_city(self) -> str:
        from src.core.i18n_utils import localized_field

        return localized_field(self, 'default_city')


class SiteBlock(models.Model):
    class BlockType(models.TextChoices):
        TEXT = 'text', _('Текст')
        HTML = 'html', _('HTML')
        IMAGE = 'image', _('Зображення')
        URL = 'url', _('Посилання')
        VISIBILITY = 'visibility', _('Видимість')

    page = models.CharField(max_length=64, db_index=True)
    key = models.CharField(max_length=64, db_index=True)
    block_type = models.CharField(max_length=16, choices=BlockType.choices, default=BlockType.TEXT)
    text_uk = models.TextField(blank=True)
    text_en = models.TextField(blank=True)
    image = models.ImageField(upload_to='blocks/', blank=True)
    alt_uk = models.CharField(max_length=255, blank=True)
    alt_en = models.CharField(max_length=255, blank=True)
    url = models.URLField(blank=True)
    is_visible = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Блок контенту')
        verbose_name_plural = _('Блоки контенту')
        constraints = [
            models.UniqueConstraint(fields=['page', 'key'], name='unique_page_key'),
        ]

    def __str__(self) -> str:
        return f'{self.page}.{self.key}'


class FAQItem(models.Model):
    question_uk = models.CharField(max_length=255)
    question_en = models.CharField(max_length=255, blank=True)
    answer_uk = models.TextField()
    answer_en = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'pk']
        verbose_name = _('FAQ')
        verbose_name_plural = _('FAQ')

    def __str__(self) -> str:
        return self.question_uk
