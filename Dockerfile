# ==============================================================================
# Ima PMS (securehotelapp.com) — All-in-One Docker Image
# Runs inside ONE container via supervisord:
#   - MariaDB (MySQL-compatible DB for ImaHotel)
#   - Redis   (ready for caching/sessions/queues)
#   - Gunicorn: ImaHotel REST API        (127.0.0.1:8001)
#   - Gunicorn: bookingEnginePms Web PMS (127.0.0.1:8000)
#   - Nginx reverse proxy                (0.0.0.0:8101 Web+API, 0.0.0.0:8102 API)
# ==============================================================================
FROM python:3.9-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEBIAN_FRONTEND=noninteractive \
    CRYPTOGRAPHY_DONT_BUILD_RUST=1

# Install OS services (MariaDB, Redis, Nginx, Supervisor) + Python build deps
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential \
        pkg-config \
        default-libmysqlclient-dev \
        libffi-dev \
        libssl-dev \
        libjpeg-dev \
        zlib1g-dev \
        libxml2-dev \
        libxslt1-dev \
        libcairo2-dev \
        mariadb-server \
        mariadb-client \
        redis-server \
        nginx \
        supervisor \
        curl \
        gzip \
        ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies first (better Docker layer caching)
COPY docker/requirements-docker.txt /app/docker/requirements-docker.txt
RUN pip install --no-cache-dir "pip<25" "setuptools<65" "wheel<0.44" \
    && pip install --no-cache-dir --no-build-isolation -r /app/docker/requirements-docker.txt

# Copy project source
COPY ImaHotel/ /app/ImaHotel/
COPY bookingEnginePms/ /app/bookingEnginePms/

# Copy runtime configs & entrypoint
COPY docker/mariadb.cnf /etc/mysql/mariadb.conf.d/99-ima-pms.cnf
COPY docker/redis.conf /etc/redis/redis.conf
COPY docker/nginx.conf /etc/nginx/nginx.conf
COPY docker/supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY docker/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY docker/seed_users.py /usr/local/bin/seed_users.py
COPY docker/seed_demo_property.py /usr/local/bin/seed_demo_property.py
COPY docker/seed_partner_clients.py /usr/local/bin/seed_partner_clients.py

# Ensure LF line endings and executable permissions
RUN sed -i 's/\r$//' /usr/local/bin/entrypoint.sh /etc/nginx/nginx.conf /etc/supervisor/conf.d/supervisord.conf /etc/redis/redis.conf /etc/mysql/mariadb.conf.d/99-ima-pms.cnf \
    && chmod +x /usr/local/bin/entrypoint.sh \
    && rm -f /etc/nginx/sites-enabled/default /etc/nginx/conf.d/default.conf

# Collect static files for both Django apps at build time
RUN mkdir -p /app/bookingEnginePms/staticfiles /app/ImaHotel/staticfiles /app/ImaHotel/media /data/sqlite /var/log/supervisor \
    && (cd /app/bookingEnginePms && DJANGO_SETTINGS_MODULE=bookingEnginePms.docker_settings python manage.py collectstatic --noinput) \
    && (cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python manage.py collectstatic --noinput)

EXPOSE 8101 8102

HEALTHCHECK --interval=30s --timeout=5s --start-period=60s --retries=3 \
    CMD curl -fsS http://127.0.0.1:8101/healthz || exit 1

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
