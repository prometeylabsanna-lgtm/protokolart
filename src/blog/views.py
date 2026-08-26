from django.db.models import Q
from django.urls import reverse
from django.utils import translation
from django.utils.translation import gettext as _
from django.views.generic import DetailView, ListView

from src.blog.models import BlogPost
from src.core.i18n_utils import localized_field


class BlogListView(ListView):
    model = BlogPost
    template_name = 'blog/list.html'
    context_object_name = 'posts'
    paginate_by = 6
    geo_page_key = 'blog'

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = _('Журнал майстерні')
        ctx['lead_source'] = 'blog'
        ctx['breadcrumb_home'] = reverse('core:home')
        ctx['breadcrumb_home_label'] = _('Вітрина')
        return ctx


class BlogDetailView(DetailView):
    model = BlogPost
    template_name = 'blog/detail.html'
    context_object_name = 'post'
    geo_page_key = 'blog'

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)

    def get_object(self, queryset=None):
        queryset = queryset or self.get_queryset()
        slug = self.kwargs['slug']
        lang = translation.get_language() or 'uk'
        if lang.startswith('en'):
            obj = queryset.filter(Q(slug_en=slug) | Q(slug_uk=slug)).first()
        else:
            obj = queryset.filter(slug_uk=slug).first()
        if obj is None:
            from django.http import Http404
            raise Http404('Post not found')
        return obj

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        post = ctx['post']
        lang = translation.get_language() or 'uk'
        ctx['page_title'] = localized_field(post, 'title')
        ctx['lead_source'] = 'blog'
        ctx['lead_source_detail'] = post.get_slug(lang)
        ctx['breadcrumb_blog'] = reverse('blog:list')
        ctx['breadcrumb_blog_label'] = _('Блог')
        ctx['breadcrumb_current'] = ctx['page_title'][:40]
        return ctx
