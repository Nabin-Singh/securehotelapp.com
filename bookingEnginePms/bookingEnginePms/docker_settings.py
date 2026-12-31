"""
Docker settings wrapper for bookingEnginePms (Web PMS & Booking Engine).

Keeps bookingEnginePms/settings.py untouched and overrides runtime configuration
from environment variables for local Windows Docker and Ubuntu production.
"""
import os
from .settings import *  # noqa: F401, F403

def _env_bool(name, default=False):
    return os.getenv(name, str(default)).strip().lower() in ('1', 'true', 'yes', 'on')

def _env_list(name, default):
    raw = os.getenv(name, '')
    if not raw.strip():
        return default
    return [item.strip() for item in raw.split(',') if item.strip()]

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY') or SECRET_KEY
DEBUG = _env_bool('DEBUG', default=False)

ALLOWED_HOSTS = _env_list(
    'ALLOWED_HOSTS',
    ['localhost', '127.0.0.1', '209.182.233.75', 'securehotelapp.com', 'www.securehotelapp.com'],
)

# Trust X-Forwarded-Proto from Nginx / upstream SSL terminator
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True

# Persist SQLite DB in a Docker volume path (fallback to repo db.sqlite3)
SQLITE_DB_PATH = os.getenv('SQLITE_DB_PATH', str(BASE_DIR / 'db.sqlite3'))
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': SQLITE_DB_PATH,
    }
}

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

# Server-to-server call to ImaHotel running inside the same container
APIURL = os.getenv('APIURL', 'http://127.0.0.1:8001/api')

STRIPE_PUBLISHABLE_KEY = os.getenv('STRIPE_PUBLISHABLE_KEY', '')
STRIPE_SECRET_KEY = os.getenv('STRIPE_SECRET_KEY', '')

EMAIL_HOST = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', '587'))
EMAIL_USE_TLS = _env_bool('EMAIL_USE_TLS', default=True)
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')

# Optional Redis cache (Redis runs inside the Ima-PMS container)
if _env_bool('USE_REDIS_CACHE', default=False):
    CACHES = {
        'default': {
            'BACKEND': 'django_redis.cache.RedisCache',
            'LOCATION': os.getenv('REDIS_URL', 'redis://127.0.0.1:6379/2'),
            'OPTIONS': {
                'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            },
        }
    }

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
