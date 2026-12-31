# Developer Handoff — Ima PMS (`securehotelapp.com`)

This document gives any developer everything needed to understand, run locally on **Windows (Docker Desktop)**, deploy to an **Ubuntu Server (Docker Compose)**, and maintain the **Ima PMS** codebase using its initialized knowledge graphs (`graphify` and `codebase-memory`).

---

## 1. Architecture Overview

This repository houses **two Django 3.2 projects** working together as a single hotel PMS & booking engine platform:

| Project | Role | Default Framework / DB |
| --- | --- | --- |
| `ImaHotel/` | Backend REST API | Django 3.2.6, DRF 3.12.4, SimpleJWT, django-allauth, **MariaDB / MySQL** (`db_ima_hotel`) |
| `bookingEnginePms/` | Web PMS & Booking Engine | Django 3.2.6 templates, `requests` client calling `ImaHotel` via `settings.APIURL`, **SQLite** (`db.sqlite3`), Stripe, xhtml2pdf, xlwt |

### All-in-One Docker Container (`Ima-PMS`)

> **Naming note:** Docker does not allow spaces in container names, so the container is named **`Ima-PMS`**.

A single container runs all services under `supervisord`:

```mermaid
flowchart LR
    Client["Browser / Host Reverse Proxy"] -->|":8101 (Web+API) / :8102 (API)"| Nginx["Nginx (:8101 / :8102)"]
    Nginx -->|"/"| Web["Gunicorn: bookingEnginePms (:8000)"]
    Nginx -->|"/api/"| API["Gunicorn: ImaHotel (:8001)"]
    Nginx -->|"/static/"| WebStatic["bookingEnginePms/staticfiles"]
    Nginx -->|"/media/"| Media["ImaHotel/media (volume)"]
    Web -->|"HTTP APIURL (127.0.0.1:8001/api)"| API
    Web --> SQLite["SQLite (/data/sqlite/db.sqlite3, volume)"]
    API --> MariaDB["MariaDB 127.0.0.1:3306 (volume)"]
    Web -.->|"optional USE_REDIS_CACHE"| Redis["Redis 127.0.0.1:6379 (volume)"]
    API -.->|"optional USE_REDIS_CACHE"| Redis
```

All internal databases and Redis bind **only** to `127.0.0.1` inside the container and are not exposed to the host network. Only ports `${APP_PORT:-8101}` (main Web+API) and `${API_PORT:-8102}` (dedicated API) are published; port `8103` stays free/reserved.

---

## 2. Repository Structure & Core Modules

```text
securehotelapp.com/
├── ImaHotel/                     # REST API Django project
│   ├── ImaHotel/
│   │   ├── settings.py           # Original settings (kept untouched)
│   │   ├── docker_settings.py    # Env-var override wrapper used by Docker
│   │   └── urls.py               # API route table (/api/...)
│   ├── user/                     # CustomUser auth & profiles
│   ├── hotelchain/, hotel/       # Chains & properties (core Hotel model)
│   ├── rooms/, room_details/     # RoomType, RoomNumber, availability
│   ├── amenities/, mealplan/     # Amenities & meal plan catalogs
│   ├── rate_plan/, rate_mapping/, rate_planner/, tax_setup/
│   ├── bookings/, guests/, payments/, bookingDatabase/
│   ├── hotel_details/, hotel_terms_condition/, nsroom_hotelproject/
│   ├── media/                    # Uploaded hotel/room media (persisted in Docker volume)
│   └── requirements.txt          # Original API dependencies
├── bookingEnginePms/             # Web PMS & Booking Engine Django project
│   ├── bookingEnginePms/
│   │   ├── settings.py           # Original settings (kept untouched)
│   │   ├── docker_settings.py    # Env-var override wrapper used by Docker
│   │   └── urls.py               # Web route table (/, /dashboard/, /bookingEngine/, ...)
│   ├── authentication/, dashboard/, frontend_django/
│   ├── propertyChain/, property/, accommodationType/, rates/, taxes/
│   ├── bookingEngine/, bookingDatabase/, booking_details/, guest_details/
│   ├── payments/, payment_details/, invoices_details/
│   ├── meal_plan_setting/, amenities_setting/
│   ├── templates/                # 80 Django HTML templates
│   ├── static/                   # Vendored CSS/JS/FontAwesome/images
│   └── db.sqlite3                # Seed SQLite DB (copied to volume on first start)
├── docker/
│   ├── apache2.conf              # Apache2 reverse-proxy VirtualHosts for 209.182.233.75
│   ├── entrypoint.sh             # Bootstrap MariaDB, SQL seeds, SQLite seed, migrations, supervisord
│   ├── seed_users.py             # Idempotent role-based user seeder
│   ├── supervisord.conf          # Process manager for MariaDB, Redis, 2× Gunicorn, Nginx
│   ├── nginx.conf                # Single-port (:8080) & api.securehotelapp.com routing
│   ├── mariadb.cnf               # MariaDB config (127.0.0.1, utf8mb4)
│   ├── redis.conf                # Redis config (127.0.0.1, AOF persistence)
│   ├── requirements-docker.txt   # Combined pinned Python dependencies
│   └── initdb/                   # Optional drop-in folder for .sql / .sql.gz seed dumps
├── Dockerfile                    # All-in-one image (python:3.9-slim-bookworm)
├── docker-compose.yml            # Single service `ima-pms`, container_name `Ima-PMS`
├── .env.example                  # Environment variable template
├── .gitattributes                # Enforces LF line endings on scripts/configs across Windows & Linux
├── .dockerignore
├── .gitignore                    # Ignores graphify-out/, codebase-memory folders, .env, SQL dumps
├── .graphifyignore               # Excludes vendored static/media assets from Graphify
├── AGENTS.md                     # Mandatory rules for graphify & codebase-memory usage
└── Developer_Handoff.md          # This file
```

### Core Abstractions (from Graphify Knowledge Graph)
- **God nodes:** `Hotel`, `getAllPropertyChainDetails()`, `RoomType`, `getAllPropertyDetailsUsingPropertyChainID()`, `Guest`, `RoomNumber`, `Booking`, `RatePlan`, `PropertyDetail`, `HotelShowSerializer`.
- **No circular imports detected** across 992 nodes and 2,240 edges.
- Existing `settings.py` files were intentionally left **untouched**; Docker uses `ImaHotel.docker_settings` and `bookingEnginePms.docker_settings`.

---

## 3. Running Locally on Windows (Docker Desktop)

### Prerequisites
- [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/) running (WSL 2 backend recommended).
- PowerShell 5.1+.

### Steps
```powershell
# 1. Create your local environment file
Copy-Item .env.example .env

# 2. (Optional) Drop any existing db_ima_hotel .sql or .sql.gz dump into docker\initdb\
#    It will be imported automatically on the FIRST container startup only.

# 3. Build and start the all-in-one Ima-PMS container
docker compose up --build -d

# 4. Watch startup logs (MariaDB init, migrations, supervisord)
docker logs -f Ima-PMS
```

### Local URLs
| Endpoint | Service |
| --- | --- |
| `http://localhost:8101/` | `bookingEnginePms` (Web PMS & Booking Engine) |
| `http://localhost:8101/admin/` | `bookingEnginePms` Django Admin |
| `http://localhost:8101/api/` | `ImaHotel` REST API (e.g. `/api/token/`) |
| `http://localhost:8102/` | Dedicated `ImaHotel` REST API + `/admin/` |
| `http://localhost:8101/healthz` | Nginx container health check (`ok`) |

### Create an Admin / Superuser (Optional)
```powershell
# ImaHotel (API) superuser
docker exec -it Ima-PMS bash -c "cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python manage.py createsuperuser"

# bookingEnginePms (Web) superuser
docker exec -it Ima-PMS bash -c "cd /app/bookingEnginePms && DJANGO_SETTINGS_MODULE=bookingEnginePms.docker_settings python manage.py createsuperuser"
```

---

## 4. Deploying to Ubuntu Server (Git + Docker Compose)

### Prerequisites on Ubuntu
- Docker Engine + Docker Compose plugin (`docker compose version`).
- Git access to this repository.

### First-Time Setup
```bash
# 1. Clone the repository
git clone <YOUR_GIT_REPO_URL> ima-pms
cd ima-pms

# 2. Create production .env from template and edit secrets!
cp .env.example .env
nano .env
```

Set these **mandatory production values** in `.env`:
```ini
APP_PORT=8101
API_PORT=8102
DEBUG=False
DJANGO_SECRET_KEY=<generate-50-char-random-string>
IMAHOTEL_SECRET_KEY=<generate-different-50-char-random-string>
ALLOWED_HOSTS=209.182.233.75,securehotelapp.com,www.securehotelapp.com,localhost,127.0.0.1
IMAHOTEL_ALLOWED_HOSTS=209.182.233.75,api.securehotelapp.com,securehotelapp.com,www.securehotelapp.com,localhost,127.0.0.1
APIURL=http://127.0.0.1:8001/api
BASE_URL=http://209.182.233.75:8101
DB_PASSWORD=<strong-db-password>
DB_ROOT_PASSWORD=<strong-root-password>
STRIPE_PUBLISHABLE_KEY=<live-key>
STRIPE_SECRET_KEY=<live-key>
EMAIL_HOST_USER=<smtp-user>
EMAIL_HOST_PASSWORD=<smtp-password>
```

Generate secret keys on Ubuntu:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(50))"
```

```bash
# 3. (Optional) Place db_ima_hotel SQL dump into ./docker/initdb/ before first start

# 4. Build and start
docker compose up --build -d

# 5. Verify all 5 internal services are RUNNING
docker exec -it Ima-PMS supervisorctl status
```

### Updating After a Code Push
```bash
cd ima-pms
git pull
docker compose up --build -d
docker logs -f Ima-PMS
```
All data in MariaDB, Redis, SQLite, and `ImaHotel/media` lives in named Docker volumes and survives rebuilds.

### Ubuntu Host Nginx Reverse Proxy (SSL Termination Example)
If you terminate HTTPS on the Ubuntu host (e.g. Certbot/Let's Encrypt), proxy both domains to `http://127.0.0.1:8101`. The container's internal Nginx automatically routes `Host: api.securehotelapp.com` directly to `ImaHotel` and `securehotelapp.com` to `bookingEnginePms`:

```nginx
server {
    listen 80;
    server_name securehotelapp.com www.securehotelapp.com api.securehotelapp.com;
    client_max_body_size 50M;

    location / {
        proxy_pass http://127.0.0.1:8101;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```
*(Run `sudo certbot --nginx -d securehotelapp.com -d www.securehotelapp.com -d api.securehotelapp.com` to enable HTTPS.)*

---

## 5. Persistent Data & Backups

| Volume Name | Container Path | Data |
| --- | --- | --- |
| `ima-pms-mysql-data` | `/var/lib/mysql` | MariaDB `db_ima_hotel` |
| `ima-pms-redis-data` | `/var/lib/redis` | Redis AOF/RDB persistence |
| `ima-pms-sqlite-data` | `/data/sqlite` | `bookingEnginePms` `db.sqlite3` |
| `ima-pms-media-data` | `/app/ImaHotel/media` | Uploaded images/files |

### Quick Database Backup & Restore
```bash
# Backup MariaDB
docker exec Ima-PMS sh -c 'mysqldump -u ima_hotel -p"$DB_PASSWORD" "$DB_NAME"' > backup_$(date +%F).sql

# Restore MariaDB
docker exec -i Ima-PMS sh -c 'mysql -u ima_hotel -p"$DB_PASSWORD" "$DB_NAME"' < backup_2026-12-31.sql

# Backup SQLite
docker cp Ima-PMS:/data/sqlite/db.sqlite3 ./sqlite_backup_$(date +%F).sqlite3
```

---

## 6. Knowledge Graphs (`graphify` & `codebase-memory`)

Both tools are initialized locally and **excluded from Git** via `.gitignore`. See [`AGENTS.md`](./AGENTS.md) for the mandatory rules.

| Tool | Local Artifact | Purpose |
| --- | --- | --- |
| **Graphify** | `graphify-out/` (`graph.html`, `graph.json`, `GRAPH_REPORT.md`, `manifest.json`) | Fast AST knowledge graph, community hubs, god nodes, browser visualization |
| **Codebase Memory MCP** | Project `K-Ima-PMS-securehotelapp.com` | Deep call-graph & Cypher queries, `trace_path`, `detect_changes`, coverage checks |

### Mandatory Update After Code Changes
```powershell
# 1. Incremental Graphify rebuild (add --force if files were deleted)
graphify update .
graphify export html

# 2. Re-index Codebase Memory MCP (via MCP tool `index_repository`)
#    repo_path: "K:/Ima-PMS/securehotelapp.com"
#    mode: "fast" (use "full" for major refactors / branch switches)
```

> **Note:** `.graphifyignore` excludes `bookingEnginePms/static/`, `ImaHotel/media/`, `__pycache__/`, and `*.sqlite3` so vendored assets (FontAwesome SVGs, CKEditor, Bootstrap) don't pollute the graph.
> To also run semantic extraction on the 80 HTML templates later, set `GEMINI_API_KEY` or run `/graphify . --mode deep`.

---

## 7. Known Issues & Technical Debt Found During Handoff

Fixes already applied so Docker boots cleanly:
- Switched base image from `python:3.9-slim-bullseye` (archived Debian 11 security repo returned 404) to `python:3.9-slim-bookworm`.
- Pinned `pip<25`, `setuptools<65`, and `wheel<0.44` with `--no-build-isolation` in `Dockerfile` (required by `django-allauth==0.45.0`).
- Pinned `reportlab==3.5.68` in `docker/requirements-docker.txt` (required by `xhtml2pdf==0.2.5`, since `reportlab>=3.6` removed `getStringIO`).
- Removed stale duplicate migration `ImaHotel/bookings/migrations/0002_initial.py` (dated `2021-08-24`, conflicted with the `2021-09-22` migration set and duplicated `hotel_id` + removed `payments_id`).

Remaining pre-existing codebase issues (**not** auto-modified — plan to address in upcoming hardening tasks):

1. **Broken URL pattern in `ImaHotel/ImaHotel/urls.py` (line 32):**
   ```python
   path('api/accounts-rest/registration/account-confirm-email/<key/', confirm_email, name='account_confirm_email'),
   ```
   Missing closing `>` on `<key>`. Should be `<key>/`.
2. **`STATIC_ROOT` bug in `ImaHotel/ImaHotel/settings.py` (line 153):**
   `os.path.join(BASE_DIR, '/static')` resolves to filesystem root `/static` due to the leading slash. *(Already overridden safely in `docker_settings.py`.)*
3. **Production hardening defaults in original `settings.py`:**
   Both `ImaHotel/settings.py` and `bookingEnginePms/settings.py` hardcode `DEBUG = True` and default fallback `SECRET_KEY = 'change-me-in-production'`. *(Overridden via `.env` in `docker_settings.py`.)*
4. **Redis not yet wired into app code:**
   Redis is installed, persisted, and running inside `Ima-PMS`, ready for future use. Set `USE_REDIS_CACHE=True` in `.env` to enable Django's Redis cache backend immediately (and wire sessions/Celery as needed).
5. **External/missing import in `ImaHotel/bookings/testing.py`:**
   Line 9 imports `roomdetailsfetch`, which does not exist in `ImaHotel/requirements.txt` or this repository.
6. **Missing files in initial git working tree:**
   `bookingEnginePms/static/BookingEngine/images/{bg,login,mm-col-bg,pro-bg,search}.html` show as deleted (`D`) in `git status`.
7. **Legacy dependency versions:**
   This project targets **Django 3.2.6** / **Python 3.9** (`python:3.9-slim-bookworm`). Note that Django 3.2 and Python 3.9 are EOL — schedule an upgrade path after stabilizing the Docker deployment.
8. **Missing `bookingEnginePms/requirements.txt`:**
   `bookingEnginePms` imports `django-mathfilters`, `stripe`, `xhtml2pdf`, `xlwt`, and `requests`, which were not listed in `ImaHotel/requirements.txt`. All of them are included in `docker/requirements-docker.txt`.

---

## 8. Troubleshooting Cheatsheet

| Symptom | Command / Fix |
| --- | --- |
| Check status of all 5 services inside container | `docker exec -it Ima-PMS supervisorctl status` |
| Restart a single service (e.g. `imahotel`) | `docker exec -it Ima-PMS supervisorctl restart imahotel` |
| View live combined logs | `docker logs -f Ima-PMS` |
| Connect to MariaDB inside container | `docker exec -it Ima-PMS mysql -u ima_hotel -p db_ima_hotel` |
| Check Redis connectivity | `docker exec -it Ima-PMS redis-cli ping` |
| Verify Nginx config syntax | `docker exec -it Ima-PMS nginx -t` |
| Re-run migrations manually | `docker exec -it Ima-PMS bash -c "cd /app/ImaHotel && DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python manage.py migrate"` |
| Wipe all data & re-import `docker/initdb/*.sql` | `docker compose down -v && docker compose up --build -d` (**destructive!**) |
| `entrypoint.sh: not found` on Linux | Check `.gitattributes` enforced LF endings (`sed -i 's/\r$//' docker/entrypoint.sh`) |
