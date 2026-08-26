import logging

import requests
from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone

from src.leads.models import Lead

logger = logging.getLogger('src.leads')


def notify_lead(lead: Lead) -> None:
    _send_email(lead)
    _send_telegram(lead)


def _send_email(lead: Lead) -> None:
    if not settings.LEAD_NOTIFY_EMAIL:
        logger.info('LEAD_NOTIFY_EMAIL not set; skip email for lead %s', lead.pk)
        return
    subject = f'[{lead.get_source_display()}] Нова заявка — {lead.name}'
    body = (
        f'Джерело: {lead.get_source_display()}\n'
        f'Деталі: {lead.source_detail or "—"}\n'
        f'Імʼя: {lead.name}\n'
        f'Контакт: {lead.contact}\n'
        f'Коментар: {lead.comment or "—"}\n'
        f'Регіон: {lead.region_code or "—"}\n'
        f'URL: {lead.page_url or "—"}\n'
        f'Мова: {lead.lang}\n'
        f'Час: {lead.created_at:%Y-%m-%d %H:%M}\n'
    )
    send_mail(subject, body, settings.LEAD_NOTIFY_EMAIL, [settings.LEAD_NOTIFY_EMAIL])
    lead.email_sent_at = timezone.now()
    lead.save(update_fields=['email_sent_at'])


def _send_telegram(lead: Lead) -> None:
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        logger.info('Telegram not configured; skip for lead %s', lead.pk)
        return
    text = (
        f'*{lead.get_source_display()}*\n'
        f'Імʼя: {lead.name}\n'
        f'Контакт: {lead.contact}\n'
        f'Коментар: {lead.comment or "—"}\n'
        f'Регіон: {lead.region_code or "—"}'
    )
    url = f'https://api.telegram.org/bot{token}/sendMessage'
    try:
        response = requests.post(
            url,
            json={'chat_id': chat_id, 'text': text, 'parse_mode': 'Markdown'},
            timeout=10,
        )
        response.raise_for_status()
        lead.telegram_sent_at = timezone.now()
        lead.save(update_fields=['telegram_sent_at'])
    except requests.RequestException:
        logger.exception('Telegram notify failed for lead %s', lead.pk)
