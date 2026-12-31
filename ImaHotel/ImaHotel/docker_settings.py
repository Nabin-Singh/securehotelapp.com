"""
Docker settings wrapper for ImaHotel (REST API).

Keeps ImaHotel/settings.py untouched and overrides runtime configuration
from environment variables for local Windows Docker and Ubuntu production.
"""
import os
from pathlib import Path
from .settings import *  # noqa: F401, F403

def _env_bool(name, default=False):
    return os.getenv(name, str(default)).strip().lower() in ('1', 'true', 'yes', 'on')

def _env_list(name, default):
    raw = os.getenv(name, '')
    if not raw.strip():
        return default
    return [item.strip() for item in raw.split(',') if item.strip()]

SECRET_KEY = os.getenv('IMAHOTEL_SECRET_KEY') or os.getenv('DJANGO_SECRET_KEY') or SECRET_KEY
DEBUG = _env_bool('DEBUG', default=False)

ALLOWED_HOSTS = _env_list(
    'IMAHOTEL_ALLOWED_HOSTS',
    ['localhost', '127.0.0.1', '209.182.233.75', 'api.securehotelapp.com', 'securehotelapp.com', 'www.securehotelapp.com'],
)

# Register AI Reservation Agent app (no extra migrations required)
if 'ai_agent' not in INSTALLED_APPS:
    INSTALLED_APPS = list(INSTALLED_APPS) + ['ai_agent']

AGENT_API_KEY = os.getenv('AGENT_API_KEY', '')

# Trust X-Forwarded-Proto from Nginx / upstream SSL terminator
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('DB_NAME', 'db_ima_hotel'),
        'USER': os.getenv('DB_USER', 'ima_hotel'),
        'PASSWORD': os.getenv('DB_PASSWORD', ''),
        'HOST': os.getenv('DB_HOST', '127.0.0.1'),
        'PORT': os.getenv('DB_PORT', '3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
        'TEST': {
            'NAME': os.getenv('DB_TEST_NAME', 'db_ima_hotel_test'),
        },
    }
}

# Fix STATIC_ROOT (original settings.py uses '/static' leading slash which resolves to filesystem root)
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATIC_URL = '/api-static/'

MEDIA_ROOT = os.getenv('MEDIA_ROOT', os.path.join(BASE_DIR, 'media'))
MEDIA_URL = '/media/'

BASE_URL = os.getenv('BASE_URL', 'http://localhost:8101')

EMAIL_HOST = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', '587'))
EMAIL_USE_TLS = _env_bool('EMAIL_USE_TLS', default=True)
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')

# Use console backend automatically when SMTP credentials are empty
if not EMAIL_HOST_USER or not EMAIL_HOST_PASSWORD:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
else:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

# Keep SIMPLE_JWT signing key synced with effective SECRET_KEY
SIMPLE_JWT = dict(SIMPLE_JWT)
SIMPLE_JWT['SIGNING_KEY'] = SECRET_KEY

# Optional Redis cache (Redis runs inside the Ima-PMS container)
if _env_bool('USE_REDIS_CACHE', default=False):
    CACHES = {
        'default': {
            'BACKEND': 'django_redis.cache.RedisCache',
            'LOCATION': os.getenv('REDIS_URL', 'redis://127.0.0.1:6379/1'),
            'OPTIONS': {
                'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            },
        }
    }

# Log errors to stderr so `docker logs Ima-PMS` captures tracebacks
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {'class': 'logging.StreamHandler'},
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}
