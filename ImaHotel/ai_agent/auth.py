"""
Authentication helper for Ima CRM AI Agent endpoints.

Accepts EITHER:
  1. Header `X-API-Key: <AGENT_API_KEY>` (constant-time compare against settings/env), OR
  2. Standard DRF SimpleJWT `Authorization: Token <jwt>` (authenticated user).
"""
import hmac
import os
from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import BasePermission
from rest_framework_simplejwt.authentication import JWTAuthentication


def get_agent_api_key():
    return os.getenv('AGENT_API_KEY', getattr(settings, 'AGENT_API_KEY', '')).strip()


class AgentAPIKeyOrJWT(BasePermission):
    """Allow request authenticated via valid X-API-Key OR SimpleJWT."""

    def has_permission(self, request, view):
        expected = get_agent_api_key()
        provided = (request.headers.get('X-API-Key') or '').strip()
        if expected and provided and hmac.compare_digest(provided, expected):
            request.agent_auth_mode = 'api_key'
            return True
        if request.user and request.user.is_authenticated:
            request.agent_auth_mode = 'jwt'
            return True
        return False


class SafeJWTAuthentication(JWTAuthentication):
    """JWT auth that lets X-API-Key fall through to permission check when no Authorization header is sent."""

    def authenticate(self, request):
        if not request.headers.get('Authorization'):
            return None
        return super().authenticate(request)
