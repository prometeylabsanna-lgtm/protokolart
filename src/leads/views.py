from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse
from django.utils import translation
from django.views import View
from django.views.generic import FormView, TemplateView

from src.geo.services import get_active_region
from src.leads.forms import LeadCreateForm
from src.leads.models import Lead
from src.leads.services import notify_lead


class LeadCreateView(FormView):
    form_class = LeadCreateForm
    http_method_names = ['post']

    def form_valid(self, form):
        lead = form.save(commit=False)
        lead.source = form.cleaned_data['source']
        lead.source_detail = form.cleaned_data.get('source_detail', '')
        lead.lang = translation.get_language() or 'uk'
        lead.page_url = self.request.build_absolute_uri()
        lead.user_agent = self.request.META.get('HTTP_USER_AGENT', '')[:500]
        region = get_active_region(self.request)
        lead.region_code = region.code if region else settings.GEO_DEFAULT_REGION_CODE
        lead.save()
        notify_lead(lead)
        self.request.session['lead_submitted'] = True
        return redirect(reverse('leads:thank_you'))

    def form_invalid(self, form):
        source = form.data.get('source', 'home')
        return redirect(f'{reverse("core:home")}?lead_error=1&source={source}')


class ThankYouView(TemplateView):
    template_name = 'leads/thank_you.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.session.pop('lead_submitted', False):
            return redirect('core:home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['page_title'] = 'Запит надіслано'
        return ctx


class GeoRegionSetView(View):
    def post(self, request, region_code):
        from django.http import HttpResponseBadRequest
        from src.geo.models import Region
        from src.geo.services import set_region_cookie

        if not Region.objects.filter(code=region_code, is_active=True).exists():
            return HttpResponseBadRequest('Invalid region')
        next_url = request.POST.get('next', reverse('core:home'))
        response = redirect(next_url)
        set_region_cookie(response, region_code)
        return response
