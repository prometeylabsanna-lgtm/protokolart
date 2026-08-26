from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _


class BlogPost(models.Model):
    slug_uk = models.SlugField(max_length=200, unique=True, allow_unicode=True)
    slug_en = models.SlugField(max_length=200, unique=True, allow_unicode=True, null=True, blank=True)
    title_uk = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255, blank=True)
    category_label_uk = models.CharField(max_length=120, blank=True)
    category_label_en = models.CharField(max_length=120, blank=True)
    lead_uk = models.TextField()
    lead_en = models.TextField(blank=True)
    body_uk = models.TextField()
    body_en = models.TextField(blank=True)
    cover = models.ImageField(upload_to='blog/', blank=True)
    cover_alt_uk = models.CharField(max_length=255, blank=True)
    cover_alt_en = models.CharField(max_length=255, blank=True)
    meta_title_uk = models.CharField(max_length=255, blank=True)
    meta_title_en = models.CharField(max_length=255, blank=True)
    meta_description_uk = models.TextField(blank=True)
    meta_description_en = models.TextField(blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ['-published_at', '-pk']
        verbose_name = _('Стаття блогу')
        verbose_name_plural = _('Статті блогу')

    def __str__(self) -> str:
        return self.title_uk

    def get_slug(self, lang: str | None = None) -> str:
        from django.utils import translation

        lang = lang or translation.get_language() or 'uk'
        if lang.startswith('en') and self.slug_en:
            return self.slug_en
        return self.slug_uk

    def get_absolute_url(self) -> str:
        return reverse('blog:detail', kwargs={'slug': self.get_slug()})

    def save(self, *args, **kwargs):
        if not self.slug_uk:
            self.slug_uk = slugify(self.title_uk, allow_unicode=True)
        if self.title_en and not self.slug_en:
            self.slug_en = slugify(self.title_en, allow_unicode=True)
        super().save(*args, **kwargs)
