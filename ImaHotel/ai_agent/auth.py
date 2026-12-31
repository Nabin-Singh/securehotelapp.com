"""
Multi-tenant Authentication & Authorization for Ima PMS AI Agent / Partner API.

Accepts EITHER:
  1. Headers `X-API-Key` + `X-API-Secret` validated against `PartnerAPIClient`
     (PBKDF2-hashed secret, active status, expiry check).
  2. Standard SimpleJWT `Authorization: Token <jwt>` (authenticated user).

Enforces tenant isolation via `ensure_hotel_allowed(request, hotel_id, scope=...)`:
  - Ima CRM (`access_all_hotels=True`) or Django `is_superuser` -> all hotels.
  - External partner keys -> ONLY `allowed_hotels` / `allowed_chains` (else HTTP 403).
  - Non-superuser JWT users -> ONLY hotels where `hotel_chain.user == request.user` (else HTTP 403).
"""
from django.db.models import Q
from django.utils import timezone
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import BasePermission
from rest_framework_simplejwt.authentication import JWTAuthentication

from hotel.models import Hotel
from .models import PartnerAPIClient


class SafeJWTAuthentication(JWTAuthentication):
    """JWT auth that lets X-API-Key/X-API-Secret fall through when no Authorization header is sent."""

    def authenticate(self, request):
        if not request.headers.get('Authorization'):
            return None
        return super().authenticate(request)


class PartnerKeyOrJWT(BasePermission):
    """Require valid (X-API-Key + X-API-Secret) OR authenticated SimpleJWT."""

    message = 'Valid X-API-Key & X-API-Secret headers (or Authorization: Token <jwt>) are required.'

    def has_permission(self, request, view):
        api_key = (request.headers.get('X-API-Key') or '').strip()
        api_secret = (request.headers.get('X-API-Secret') or '').strip()

        if api_key or api_secret:
            if not api_key or not api_secret:
                return False
            client = PartnerAPIClient.objects.filter(api_key=api_key, is_active=True).first()
            if not client or client.is_expired():
                return False
            if not client.check_secret(api_secret):
                return False
            # Record usage timestamp cleanly
            PartnerAPIClient.objects.filter(id=client.id).update(last_used_at=timezone.now())
            request.api_client = client
            request.agent_auth_mode = 'partner_api_key'
            return True

        if request.user and request.user.is_authenticated:
            request.api_client = None
            request.agent_auth_mode = 'jwt'
            return True

        return False


def ensure_hotel_allowed(request, hotel_id, scope=None):
    """
    Raise HTTP 403 PermissionDenied if the caller is not allowed to access
    `hotel_id` or lacks the required `scope`.
    """
    client = getattr(request, 'api_client', None)
    if client is not None:
        if scope and not client.has_scope(scope):
            raise PermissionDenied(f'API key does not have required scope: {scope}.')
        if not client.can_access_hotel(hotel_id):
            raise PermissionDenied('This API key is not authorized to access this hotel.')
        return

    user = getattr(request, 'user', None)
    if not user or not user.is_authenticated:
        raise PermissionDenied('Authentication required.')
    if user.is_superuser:
        return
    if not Hotel.objects.filter(
        Q(hotel_chain__user=user) | Q(hotel_chain__staff_users=user),
        id=hotel_id,
    ).exists():
        raise PermissionDenied('Your account is not authorized to access this hotel.')
