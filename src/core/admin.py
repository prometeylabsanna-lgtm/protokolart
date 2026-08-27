from unfold.admin import ModelAdmin
from django.contrib import admin

from src.blog.models import BlogPost
from src.core.admin_site_content_proxies import register_site_content_admins
from src.core.models import FAQItem, SiteSettings
from src.directions.models import HotelPackage, HotelShot, ReviewCard, WorkItem
from src.geo.models import GeoContext, Region
from src.leads.models import Lead


@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


@admin.register(FAQItem)
class FAQItemAdmin(ModelAdmin):
    list_display = ('question_uk', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')


@admin.register(Region)
class RegionAdmin(ModelAdmin):
    list_display = ('name_uk', 'code', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')


@admin.register(GeoContext)
class GeoContextAdmin(ModelAdmin):
    list_display = ('region', 'page_key', 'headline_uk')
    list_filter = ('page_key', 'region')


@admin.register(WorkItem)
class WorkItemAdmin(ModelAdmin):
    list_display = ('label_uk', 'direction', 'region', 'sort_order', 'is_active')
    list_filter = ('direction', 'region')


@admin.register(ReviewCard)
class ReviewCardAdmin(ModelAdmin):
    list_display = ('title_uk', 'direction', 'region', 'author_uk', 'is_active')
    list_filter = ('direction', 'region')


@admin.register(HotelPackage)
class HotelPackageAdmin(ModelAdmin):
    list_display = ('title_uk', 'sort_order', 'is_active')


@admin.register(HotelShot)
class HotelShotAdmin(ModelAdmin):
    list_display = ('label_uk', 'sort_order', 'is_active')


@admin.register(Lead)
class LeadAdmin(ModelAdmin):
    list_display = ('name', 'contact', 'source', 'created_at', 'status')
    list_filter = ('source', 'status')
    readonly_fields = ('created_at', 'email_sent_at', 'telegram_sent_at')


@admin.register(BlogPost)
class BlogPostAdmin(ModelAdmin):
    list_display = ('title_uk', 'published_at', 'is_published')
    list_filter = ('is_published',)
    prepopulated_fields = {'slug_uk': ('title_uk',), 'slug_en': ('title_en',)}


register_site_content_admins(admin.site)
