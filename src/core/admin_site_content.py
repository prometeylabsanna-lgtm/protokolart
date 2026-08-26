from django import forms
from django.contrib import messages
from django.core.cache import cache
from django.core.files.uploadedfile import UploadedFile
from django.shortcuts import redirect
from django.template.response import TemplateResponse
from django.urls import reverse

from src.core.block_defaults import (
    block_field_name,
    ensure_block,
    get_block_meta,
    parse_block_field,
)
from src.core.models import SiteBlock, SiteSettings
from src.core.site_content_registry import ContentSection, get_section_by_admin_model
from src.core.admin_site_content_widgets import CmsCheckbox, CmsFileInput, CmsTextarea, CmsTextInput


SITE_BLOCKS_CACHE_KEY = 'site_blocks'


def build_section_form(section: ContentSection) -> type[forms.Form]:
    fields: dict = {}
    for key in section.blocks:
        meta = get_block_meta(section.page, key)
        block_type = meta['block_type']
        if block_type == SiteBlock.BlockType.IMAGE:
            fields[block_field_name(section.page, key, 'image')] = forms.ImageField(
                required=False,
                label=meta['label'],
                widget=CmsFileInput,
            )
            fields[block_field_name(section.page, key, 'alt_uk')] = forms.CharField(
                required=False,
                label=f'{meta["label"]} — alt UA',
                widget=CmsTextInput,
            )
            fields[block_field_name(section.page, key, 'alt_en')] = forms.CharField(
                required=False,
                label=f'{meta["label"]} — alt EN',
                widget=CmsTextInput,
            )
        elif block_type == SiteBlock.BlockType.URL:
            fields[block_field_name(section.page, key, 'url')] = forms.URLField(
                required=False,
                label=meta['label'],
                widget=CmsTextInput,
            )
        elif block_type == SiteBlock.BlockType.VISIBILITY:
            fields[block_field_name(section.page, key, 'visible')] = forms.BooleanField(
                required=False,
                label=meta['label'],
                widget=CmsCheckbox,
            )
        else:
            rows = 4 if meta.get('multiline') else 2
            fields[block_field_name(section.page, key, 'text_uk')] = forms.CharField(
                required=False,
                label=f'{meta["label"]} — UA',
                widget=CmsTextarea(attrs={'rows': rows}),
            )
            fields[block_field_name(section.page, key, 'text_en')] = forms.CharField(
                required=False,
                label=f'{meta["label"]} — EN',
                widget=CmsTextarea(attrs={'rows': rows}),
            )

    if section.visibility_key:
        fields['section_visible'] = forms.BooleanField(
            required=False,
            label='Показувати секцію на сайті',
            widget=CmsCheckbox,
        )

    class SectionForm(forms.Form):
        pass

    for name, field in fields.items():
        SectionForm.base_fields[name] = field
    SectionForm.section = section
    return SectionForm


def _initial_for_section(section: ContentSection) -> dict:
    initial: dict = {}
    for key in section.blocks:
        block = ensure_block(section.page, key)
        meta = get_block_meta(section.page, key)
        block_type = meta['block_type']
        if block_type == SiteBlock.BlockType.IMAGE:
            initial[block_field_name(section.page, key, 'alt_uk')] = block.alt_uk
            initial[block_field_name(section.page, key, 'alt_en')] = block.alt_en
        elif block_type == SiteBlock.BlockType.URL:
            initial[block_field_name(section.page, key, 'url')] = block.url
        elif block_type == SiteBlock.BlockType.VISIBILITY:
            initial[block_field_name(section.page, key, 'visible')] = block.is_visible
        else:
            initial[block_field_name(section.page, key, 'text_uk')] = block.text_uk
            initial[block_field_name(section.page, key, 'text_en')] = block.text_en

    if section.visibility_key:
        vis = ensure_block(section.page, section.visibility_key)
        initial['section_visible'] = vis.is_visible
    return initial


def save_section_form(form: forms.Form) -> None:
    section: ContentSection = form.section
    if section.visibility_key and 'section_visible' in form.cleaned_data:
        vis = ensure_block(section.page, section.visibility_key)
        vis.block_type = SiteBlock.BlockType.VISIBILITY
        vis.is_visible = form.cleaned_data['section_visible']
        vis.save(update_fields=['is_visible', 'block_type'])

    for name, value in form.cleaned_data.items():
        parsed = parse_block_field(name)
        if not parsed:
            continue
        page, key, suffix = parsed
        block = ensure_block(page, key)
        meta = get_block_meta(page, key)
        block.block_type = meta['block_type']
        if suffix == 'text_uk':
            block.text_uk = value or ''
        elif suffix == 'text_en':
            block.text_en = value or ''
        elif suffix == 'alt_uk':
            block.alt_uk = value or ''
        elif suffix == 'alt_en':
            block.alt_en = value or ''
        elif suffix == 'url':
            block.url = value or ''
        elif suffix == 'visible':
            block.is_visible = bool(value)
        elif suffix == 'image' and isinstance(value, UploadedFile):
            block.image = value
        block.save()
    cache.delete(SITE_BLOCKS_CACHE_KEY)


def site_content_section_view(request, section: ContentSection, model_admin):
    SiteSettings.load()
    form_class = build_section_form(section)
    if request.method == 'POST':
        form = form_class(request.POST, request.FILES)
        if form.is_valid():
            save_section_form(form)
            messages.success(request, 'Збережено.')
            return redirect(request.path)
        messages.error(request, 'Перевірте форму.')
    else:
        form = form_class(initial=_initial_for_section(section))

    grouped_fields = []
    if section.field_groups:
        for group in section.field_groups:
            names = []
            for key in group.keys:
                meta = get_block_meta(section.page, key)
                block_type = meta['block_type']
                if block_type == SiteBlock.BlockType.IMAGE:
                    names.extend([
                        block_field_name(section.page, key, 'image'),
                        block_field_name(section.page, key, 'alt_uk'),
                        block_field_name(section.page, key, 'alt_en'),
                    ])
                elif block_type == SiteBlock.BlockType.URL:
                    names.append(block_field_name(section.page, key, 'url'))
                else:
                    names.extend([
                        block_field_name(section.page, key, 'text_uk'),
                        block_field_name(section.page, key, 'text_en'),
                    ])
            grouped_fields.append({'title': group.title, 'fields': names})
    else:
        grouped_fields.append({'title': section.title, 'fields': list(form.fields.keys())})

    grouped_bound_fields = []
    image_previews: dict[str, str] = {}
    for key in section.blocks:
        meta = get_block_meta(section.page, key)
        if meta['block_type'] == SiteBlock.BlockType.IMAGE:
            block = ensure_block(section.page, key)
            field_name = block_field_name(section.page, key, 'image')
            if block.image:
                image_previews[field_name] = block.image.url

    for group in grouped_fields:
        bound = []
        for field_name in group['fields']:
            if field_name not in form.fields:
                continue
            bound.append({
                'field': form[field_name],
                'preview': image_previews.get(field_name, ''),
            })
        grouped_bound_fields.append({'title': group['title'], 'fields': bound})

    context = {
        **model_admin.admin_site.each_context(request),
        'title': section.title,
        'section': section,
        'form': form,
        'grouped_bound_fields': grouped_bound_fields,
        'preview_url': section.preview_url,
        'opts': model_admin.model._meta,
        'has_view_permission': True,
        'has_change_permission': model_admin.has_change_permission(request),
    }
    return TemplateResponse(request, 'admin/core/site_content_page.html', context)


class SiteContentSectionAdminMixin:
    section: ContentSection | None = None

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        return redirect(reverse(f'admin:core_{self.section.admin_model_name}_change', args=[1]))

    def change_view(self, request, object_id, form_url='', extra_context=None):
        return site_content_section_view(request, self.section, self)
