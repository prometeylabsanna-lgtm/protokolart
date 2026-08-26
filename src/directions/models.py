from django.db import models
from django.utils.translation import gettext_lazy as _


class DirectionSlug(models.TextChoices):
    PROTOCOL = 'protocol', _('Офіційний протокол')
    THANKS = 'thanks', _('Подяки та грамоти')
    INSTITUTIONS = 'institutions', _('Установи та бізнес')
    HOME = 'home', _('Вітрина')
    HOTELS = 'hotels', _('Готелі')


class WorkItem(models.Model):
    direction = models.CharField(max_length=32, choices=DirectionSlug.choices)
    label_uk = models.CharField(max_length=120)
    label_en = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to='works/', blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'pk']
        verbose_name = _('Робота в галереї')
        verbose_name_plural = _('Роботи в галереї')

    def __str__(self) -> str:
        return self.label_uk


class ReviewCard(models.Model):
    direction = models.CharField(max_length=32, choices=DirectionSlug.choices)
    title_uk = models.CharField(max_length=255, blank=True)
    title_en = models.CharField(max_length=255, blank=True)
    description_uk = models.TextField(blank=True)
    description_en = models.TextField(blank=True)
    quote_uk = models.TextField()
    quote_en = models.TextField(blank=True)
    author_uk = models.CharField(max_length=255)
    author_en = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to='reviews/', blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'pk']
        verbose_name = _('Відгук')
        verbose_name_plural = _('Відгуки')

    def __str__(self) -> str:
        return self.title_uk or self.author_uk


class HotelPackage(models.Model):
    title_uk = models.CharField(max_length=120)
    title_en = models.CharField(max_length=120, blank=True)
    description_uk = models.CharField(max_length=255)
    description_en = models.CharField(max_length=255, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'pk']
        verbose_name = _('HoReCa пакет')
        verbose_name_plural = _('HoReCa пакети')

    def __str__(self) -> str:
        return self.title_uk


class HotelShot(models.Model):
    label_uk = models.CharField(max_length=120)
    label_en = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to='hotels/', blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'pk']
        verbose_name = _('Фото HoReCa')
        verbose_name_plural = _('Фото HoReCa')

    def __str__(self) -> str:
        return self.label_uk
