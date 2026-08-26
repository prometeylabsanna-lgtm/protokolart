from django.db import models
from django.utils.translation import gettext_lazy as _


class LeadSource(models.TextChoices):
    HOME = 'home', _('Вітрина')
    PROTOCOL = 'protocol', _('Протокол')
    THANKS = 'thanks', _('Подяки')
    INSTITUTIONS = 'institutions', _('Установи')
    HOTELS = 'hotels', _('Готелі')
    BLOG = 'blog', _('Блог')


class LeadStatus(models.TextChoices):
    NEW = 'new', _('Новий')
    CONTACTED = 'contacted', _('Звʼязались')
    CLOSED = 'closed', _('Закритий')


class Lead(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    source = models.CharField(max_length=32, choices=LeadSource.choices)
    source_detail = models.CharField(max_length=255, blank=True)
    name = models.CharField(max_length=120)
    contact = models.CharField(max_length=255)
    comment = models.TextField(blank=True)
    region_code = models.CharField(max_length=64, blank=True)
    page_url = models.URLField(max_length=500, blank=True)
    lang = models.CharField(max_length=8, default='uk')
    user_agent = models.CharField(max_length=500, blank=True)
    status = models.CharField(max_length=16, choices=LeadStatus.choices, default=LeadStatus.NEW)
    email_sent_at = models.DateTimeField(null=True, blank=True)
    telegram_sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Заявка')
        verbose_name_plural = _('Заявки')

    def __str__(self) -> str:
        return f'{self.name} · {self.get_source_display()}'
