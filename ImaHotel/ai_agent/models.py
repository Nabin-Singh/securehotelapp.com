import secrets
from django.contrib.auth.hashers import check_password, make_password
from django.db import models
from django.utils import timezone

from hotel.models import Hotel
from hotelchain.models import HotelChain

DEFAULT_SCOPES = 'read,quote,reserve,confirm_payment,cancel'


def generate_api_key(prefix='imapms_live'):
    return f'{prefix}_{secrets.token_urlsafe(18)}'


def generate_api_secret(prefix='sec'):
    return f'{prefix}_{secrets.token_urlsafe(32)}'


class PartnerAPIClient(models.Model):
    """
    Database-backed multi-tenant API credentials for Ima CRM and external partners.

    - Ima CRM: `access_all_hotels=True` (accesses all chains/hotels/resorts).
    - External companies: `access_all_hotels=False` with explicit `allowed_chains`
      and/or `allowed_hotels`.
    """
    name = models.CharField(max_length=120, help_text='Company or integration name (e.g., Ima CRM Production)')
    api_key = models.CharField(
        max_length=100,
        unique=True,
        db_index=True,
        blank=True,
        help_text='Public key ID sent in X-API-Key header. Auto-generated if left blank.',
    )
    api_secret_hash = models.CharField(
        max_length=255,
        blank=True,
        help_text='PBKDF2 hash of the secret (never stored in plaintext).',
    )
    access_all_hotels = models.BooleanField(
        default=False,
        help_text='Grant access to ALL hotels/resorts across all chains (enable ONLY for Ima CRM).',
    )
    allowed_chains = models.ManyToManyField(
        HotelChain,
        blank=True,
        related_name='partner_api_clients',
        help_text='All hotels in these chains are accessible (ignored if access_all_hotels is True).',
    )
    allowed_hotels = models.ManyToManyField(
        Hotel,
        blank=True,
        related_name='partner_api_clients',
        help_text='Specific hotels accessible to this client (ignored if access_all_hotels is True).',
    )
    scopes = models.CharField(
        max_length=255,
        default=DEFAULT_SCOPES,
        help_text='Comma-separated permissions: read,quote,reserve,confirm_payment,cancel',
    )
    is_active = models.BooleanField(default=True, help_text='Uncheck to instantly revoke this key.')
    expires_at = models.DateTimeField(null=True, blank=True, help_text='Optional expiry date/time.')
    last_used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'partner_api_client'
        verbose_name = 'Partner API Client'
        verbose_name_plural = 'Partner API Clients'
        ordering = ['-created_at']

    def __str__(self):
        scope_label = 'ALL HOTELS' if self.access_all_hotels else 'SCOPED'
        state = 'ACTIVE' if self.is_active else 'REVOKED'
        return f'{self.name} [{scope_label} | {state}]'

    def set_secret(self, raw_secret):
        self.api_secret_hash = make_password(raw_secret)

    def check_secret(self, raw_secret):
        if not self.api_secret_hash or not raw_secret:
            return False
        return check_password(raw_secret, self.api_secret_hash)

    def is_expired(self):
        return bool(self.expires_at and timezone.now() >= self.expires_at)

    def has_scope(self, scope):
        if not scope:
            return True
        allowed = {s.strip().lower() for s in (self.scopes or '').split(',') if s.strip()}
        return '*' in allowed or scope.strip().lower() in allowed

    def can_access_hotel(self, hotel_id):
        if self.access_all_hotels:
            return True
        if self.allowed_hotels.filter(id=hotel_id).exists():
            return True
        return Hotel.objects.filter(id=hotel_id, hotel_chain__in=self.allowed_chains.all()).exists()

    def save(self, *args, **kwargs):
        if not self.api_key:
            self.api_key = generate_api_key()
        super().save(*args, **kwargs)
