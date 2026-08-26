from django import forms
from django.utils.translation import gettext_lazy as _

from src.leads.models import Lead, LeadSource


class LeadForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput())

    class Meta:
        model = Lead
        fields = ('name', 'contact', 'comment')
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'lead-form__input',
                'autocomplete': 'name',
                'placeholder': _('Як до вас звертатися'),
            }),
            'contact': forms.TextInput(attrs={
                'class': 'lead-form__input',
                'autocomplete': 'tel email',
                'placeholder': _('+380 · або пошта'),
            }),
            'comment': forms.Textarea(attrs={
                'class': 'lead-form__textarea',
                'rows': 2,
                'placeholder': _('Формат, тираж, дата події'),
            }),
        }

    def clean_website(self):
        value = self.cleaned_data.get('website', '')
        if value:
            raise forms.ValidationError('Spam detected')
        return value


class LeadCreateForm(LeadForm):
    source = forms.ChoiceField(choices=LeadSource.choices, widget=forms.HiddenInput())
    source_detail = forms.CharField(required=False, widget=forms.HiddenInput())
