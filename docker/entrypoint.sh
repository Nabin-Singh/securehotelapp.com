#!/usr/bin/env bash
set -euo pipefail

echo "[Ima-PMS] Starting container initialization..."

# Defaults (can be overridden via .env / docker-compose)
DB_NAME="${DB_NAME:-db_ima_hotel}"
DB_USER="${DB_USER:-ima_hotel}"
DB_PASSWORD="${DB_PASSWORD:-ima_hotel_dev_pass}"
DB_ROOT_PASSWORD="${DB_ROOT_PASSWORD:-root_dev_pass}"
SQLITE_DB_PATH="${SQLITE_DB_PATH:-/data/sqlite/db.sqlite3}"
RUN_MIGRATIONS="${RUN_MIGRATIONS:-true}"
export IMAHOTEL_WORKERS="${IMAHOTEL_WORKERS:-2}"
export BOOKINGENGINE_WORKERS="${BOOKINGENGINE_WORKERS:-2}"

# Ensure runtime directories exist with correct ownership
mkdir -p /var/lib/mysql /run/mysqld /var/lib/redis /data/sqlite /app/ImaHotel/media /var/log/supervisor
chown -R mysql:mysql /var/lib/mysql /run/mysqld
chown -R redis:redis /var/lib/redis

# Initialize MariaDB system tables on first boot
if [ ! -d "/var/lib/mysql/mysql" ]; then
    echo "[Ima-PMS] Initializing MariaDB data directory..."
    mariadb-install-db --user=mysql --datadir=/var/lib/mysql > /dev/null
fi

# Start MariaDB temporarily to configure DB, user, import dumps, and run migrations
echo "[Ima-PMS] Starting temporary MariaDB instance for bootstrap..."
mysqld_safe --datadir=/var/lib/mysql --user=mysql --bind-address=127.0.0.1 --skip-networking=0 >/var/log/supervisor/mariadb-init.log 2>&1 &
TEMP_PID=$!

# Wait until MariaDB is ready (up to 60s)
READY=0
for i in $(seq 1 60); do
    if mysqladmin ping -h 127.0.0.1 --silent >/dev/null 2>&1 || mysqladmin ping --silent >/dev/null 2>&1; then
        READY=1
        break
    fi
    sleep 1
done
if [ "$READY" -ne 1 ]; then
    echo "[Ima-PMS] ERROR: MariaDB failed to start during initialization." >&2
    cat /var/log/supervisor/mariadb-init.log >&2 || true
    exit 1
fi

# Run SQL commands using unix socket (no password) or root password if already set
MYSQL_ROOT=(mysql -u root)
if ! "${MYSQL_ROOT[@]}" -e "SELECT 1;" >/dev/null 2>&1; then
    MYSQL_ROOT=(mysql -u root -p"${DB_ROOT_PASSWORD}")
fi

echo "[Ima-PMS] Ensuring database '${DB_NAME}' and user '${DB_USER}' exist..."
"${MYSQL_ROOT[@]}" <<-EOSQL
    CREATE DATABASE IF NOT EXISTS \`${DB_NAME}\` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
    CREATE USER IF NOT EXISTS '${DB_USER}'@'localhost' IDENTIFIED BY '${DB_PASSWORD}';
    CREATE USER IF NOT EXISTS '${DB_USER}'@'127.0.0.1' IDENTIFIED BY '${DB_PASSWORD}';
    ALTER USER '${DB_USER}'@'localhost' IDENTIFIED BY '${DB_PASSWORD}';
    ALTER USER '${DB_USER}'@'127.0.0.1' IDENTIFIED BY '${DB_PASSWORD}';
    GRANT ALL PRIVILEGES ON \`${DB_NAME}\`.* TO '${DB_USER}'@'localhost';
    GRANT ALL PRIVILEGES ON \`${DB_NAME}\`.* TO '${DB_USER}'@'127.0.0.1';
    FLUSH PRIVILEGES;
EOSQL

# One-time SQL dump import from docker/initdb/ (mounted at /docker-entrypoint-initdb.d)
INIT_MARKER="/var/lib/mysql/.ima_pms_initialized"
if [ ! -f "$INIT_MARKER" ]; then
    if [ -d "/docker-entrypoint-initdb.d" ]; then
        shopt -s nullglob
        for f in /docker-entrypoint-initdb.d/*.sql /docker-entrypoint-initdb.d/*.sql.gz; do
            echo "[Ima-PMS] Importing SQL seed file: $(basename "$f")"
            case "$f" in
                *.sql)    "${MYSQL_ROOT[@]}" "${DB_NAME}" < "$f" ;;
                *.sql.gz) gunzip -c "$f" | "${MYSQL_ROOT[@]}" "${DB_NAME}" ;;
            esac
        done
        shopt -u nullglob
    fi
    touch "$INIT_MARKER"
    chown mysql:mysql "$INIT_MARKER"
fi

# Seed SQLite DB for bookingEnginePms on first run (preserve existing volume data)
if [ ! -f "$SQLITE_DB_PATH" ] && [ -f "/app/bookingEnginePms/db.sqlite3" ]; then
    echo "[Ima-PMS] Seeding SQLite database at ${SQLITE_DB_PATH}..."
    cp /app/bookingEnginePms/db.sqlite3 "$SQLITE_DB_PATH"
fi

# Run Django migrations for both projects
if [ "${RUN_MIGRATIONS}" = "true" ]; then
    echo "[Ima-PMS] Running migrations for ImaHotel..."
    (cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python manage.py migrate --noinput)

    echo "[Ima-PMS] Running migrations for bookingEnginePms..."
    (cd /app/bookingEnginePms && DJANGO_SETTINGS_MODULE=bookingEnginePms.docker_settings python manage.py migrate --noinput)
else
    echo "[Ima-PMS] Skipping migrations (RUN_MIGRATIONS=${RUN_MIGRATIONS})."
fi

# Optional idempotent role-based user seeding (set SEED_USERS=true and SEED_USER_PASSWORD in .env)
if [ "${SEED_USERS:-false}" = "true" ] && [ -n "${SEED_USER_PASSWORD:-}" ]; then
    echo "[Ima-PMS] Seeding role-based users for ImaHotel..."
    (cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python /usr/local/bin/seed_users.py imahotel)

    echo "[Ima-PMS] Seeding role-based users for bookingEnginePms..."
    (cd /app/bookingEnginePms && DJANGO_SETTINGS_MODULE=bookingEnginePms.docker_settings python /usr/local/bin/seed_users.py bookingenginepms)
fi

# Optional idempotent demo property seeding (Grand Heritage Resort, 50% inventory open 2027)
if [ "${SEED_DEMO_PROPERTY:-false}" = "true" ]; then
    echo "[Ima-PMS] Seeding demo property (Grand Heritage Resort)..."
    (cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python /usr/local/bin/seed_demo_property.py)
fi

# Optional idempotent master PartnerAPIClient for Ima CRM (access_all_hotels=True)
if [ -n "${IMA_CRM_API_KEY:-}" ] && [ -n "${IMA_CRM_API_SECRET:-}" ]; then
    echo "[Ima-PMS] Seeding master Ima CRM PartnerAPIClient..."
    (cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python /usr/local/bin/seed_partner_clients.py)
fi

# Stop temporary MariaDB cleanly before handing off to supervisord
echo "[Ima-PMS] Stopping temporary MariaDB instance..."
mysqladmin -u root -p"${DB_ROOT_PASSWORD}" shutdown >/dev/null 2>&1 || mysqladmin -u root shutdown >/dev/null 2>&1 || kill "$TEMP_PID" || true
wait "$TEMP_PID" 2>/dev/null || true

# Clean stale PID/socket if any
rm -f /run/mysqld/mysqld.pid /run/mysqld/mysqld.sock

echo "[Ima-PMS] Starting supervisord (MariaDB, Redis, ImaHotel API, bookingEnginePms Web, Nginx)..."
exec /usr/bin/supervisord -c /etc/supervisor/conf.d/supervisord.conf
