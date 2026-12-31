# Ima PMS (`securehotelapp.com`)

Hotel Property Management System (PMS) and Booking Engine built with two Django 3.2 projects running together inside a single all-in-one Docker container (**`Ima-PMS`**):

- **`ImaHotel/`** — Backend REST API (DRF, SimpleJWT, django-allauth, **MariaDB**)
- **`bookingEnginePms/`** — Web PMS & Booking Engine frontend (Django templates, **SQLite**, Stripe, PDF/Excel reports)
- **Nginx** + **Redis** + **MariaDB** + **Gunicorn** (both apps) managed by `supervisord`

For full architecture diagrams, knowledge-graph workflow (`graphify` / `codebase-memory`), and technical debt notes, see [`Developer_Handoff.md`](./Developer_Handoff.md).

---

## Port Mapping (Identical on Windows Local & Ubuntu Production `209.182.233.75`)

| Host Port | Container Port | Service / URL | Notes |
| --- | --- | --- | --- |
| **`8101`** | `8101` | **Main App (Nginx)** — `/` Web PMS, `/admin/` Web Admin, `/api/` REST API, `/static/`, `/media/`, `/healthz` | Primary entry point |
| **`8102`** | `8102` | **Dedicated API (Nginx)** — `/` `ImaHotel` REST API, `/admin/` API Admin, `/api-static/`, `/media/` | Direct API access |
| **`8103`** | *(unmapped)* | **Reserved free port** | Kept free for future service |

### Live URLs (All 4 Work as Postman `base_url` — **No Trailing Slash**)

| Environment | Web PMS | Web Admin | API (`base_url` via 8101 / main domain) | Dedicated API (`base_url` via 8102 / api domain) |
| --- | --- | --- | --- | --- |
| **Windows (Local)** | `http://localhost:8101/` | `http://localhost:8101/admin/` | `http://localhost:8101` | `http://localhost:8102` *(API admin at `/admin/`)* |
| **Production (HTTPS)** | `https://securehotelapp.com/` | `https://securehotelapp.com/admin/` | `https://securehotelapp.com` | `https://api.securehotelapp.com` *(recommended for Postman & Ima CRM)* |
| **Production (Raw IP)** | `http://209.182.233.75:8101/` | `http://209.182.233.75:8101/admin/` | `http://209.182.233.75:8101` | `http://209.182.233.75:8102` |

Internal services (`MariaDB :3306`, `Redis :6379`, `bookingEnginePms :8000`, `ImaHotel :8001`) bind only to `127.0.0.1` inside the `Ima-PMS` container and are not exposed publicly.

---

## Users & Roles

> **Security notice:** All seeded accounts below share the initial password requested for setup: **`9871192979@securehotel`**. **Change these passwords immediately on the production server** (`209.182.233.75`) after initial verification.

| Role / Django Group | Email (Web PMS & API Login) | Web Admin Username (`:8101/admin/`) | `is_superuser` | `is_staff` | Intended Responsibilities |
| --- | --- | --- | --- | --- | --- |
| **Super Admin** | `superadmin@securehotelapp.com` | `superadmin` | Yes | Yes | Full platform and Django Admin access across both `ImaHotel` (`:8102/admin/`) and `bookingEnginePms` (`:8101/admin/`) |
| **Hotel Chain Owner** | `owner@grandheritageresort.demo` | `owner` | No | Yes | Owns **Grand Heritage Group** (`https://grandheritageresort.demo`), manages properties, tax setup, payments, and reports |
| **Property Manager** | `manager@grandheritageresort.demo` | `manager` | No | Yes | Assigned staff on Grand Heritage Group — manages property details, room types, rates, meal plans, amenities, terms & invoices |
| **Front Desk / Receptionist** | `frontdesk@grandheritageresort.demo` | `frontdesk` | No | No | Assigned staff on Grand Heritage Group — handles day-to-day bookings, check-ins/outs, room assignments, and guest profiles |
| **Reservations Agent** | `reservations@grandheritageresort.demo` | `reservations` | No | No | Assigned staff on Grand Heritage Group — manages availability lookups, rate inquiries, new reservations, and guest details |
| **Accountant / Finance** | `accounts@grandheritageresort.demo` | `accounts` | No | No | Assigned staff on Grand Heritage Group — manages payments, invoices (PDF/Excel export), and tax reports |

### How Login Works
- **Web PMS Login** (`http://<host>:8101/authentication/login/`): Use the **Email** column + password. (`bookingEnginePms` authenticates via `ImaHotel` SimpleJWT at `/api/token/`.)
- **REST API JWT Token** (`POST http://<host>:8101/api/token/` or `http://<host>:8102/api/token/`):
  ```json
  { "email": "superadmin@securehotelapp.com", "password": "9871192979@securehotel" }
  ```
- **API Django Admin** (`http://<host>:8102/admin/`): Log in with **Email** (`superadmin@securehotelapp.com`, `owner@grandheritageresort.demo`, or `manager@grandheritageresort.demo`).
- **Web Django Admin** (`http://<host>:8101/admin/`): Log in with **Username** (`superadmin`, `owner`, or `manager`).

> **Important note on permissions:** Every user is assigned to its matching Django `Group` in both databases, has a `Profile`, and has a verified `allauth` `EmailAddress` in `ImaHotel`. At the code level, this legacy codebase currently checks authentication (`IsAuthenticated`) and Django admin flags (`is_superuser`/`is_staff`) rather than fine-grained per-Group RBAC on every API view — enforce group-level permission classes before opening non-admin accounts to untrusted staff.

### Seeding Users on Ubuntu Production
The container automatically creates/updates these users on startup when `.env` contains:
```ini
SEED_USERS=true
SEED_USER_PASSWORD=<your-password>
```
Or run manually at any time inside a running container:
```bash
docker exec -e SEED_USER_PASSWORD='<password>' Ima-PMS python /usr/local/bin/seed_users.py all
```

---

## Quick Start — Windows (Docker Desktop)

```powershell
# 1. Copy env template if .env doesn't exist yet
Copy-Item .env.example .env

# 2. Build & start container `Ima-PMS` on ports 8101 & 8102
docker compose up --build -d

# 3. Check container health & all 5 services
docker ps --filter "name=Ima-PMS"
docker exec -it Ima-PMS supervisorctl status
```

---

## Quick Start — Ubuntu Server (`209.182.233.75`)

```bash
# 1. Clone repo on server
git clone <YOUR_GIT_REPO_URL> ima-pms
cd ima-pms

# 2. Create .env from template (ports 8101/8102 are already set)
cp .env.example .env
nano .env   # set strong SECRET_KEYs, DB passwords, SEED_USERS/SEED_USER_PASSWORD, Stripe, SMTP

# 3. Ensure firewall allows 8101 & 8102 (if ufw is active)
sudo ufw allow 8101/tcp
sudo ufw allow 8102/tcp

# 4. Build & start
docker compose up --build -d

# 5. Verify health & internal services
curl -f http://127.0.0.1:8101/healthz
docker exec -it Ima-PMS supervisorctl status
```

### Updating Production After a Push
```bash
cd ima-pms
git pull
docker compose up --build -d
```

---

## Useful Docker Commands

```bash
docker logs -f Ima-PMS                           # Live combined logs
docker exec -it Ima-PMS supervisorctl status     # Status of mariadb, redis, imahotel, bookingenginepms, nginx
docker exec -it Ima-PMS supervisorctl restart imahotel
docker exec -it Ima-PMS redis-cli ping           # Expect PONG
docker exec -it Ima-PMS mysql -u ima_hotel -p db_ima_hotel
docker compose down                              # Stop (volumes persist)
```

---

## Apache2 Reverse Proxy (Production `209.182.233.75`)
A ready-to-use Apache2 config is provided at [`docker/apache2.conf`](./docker/apache2.conf):
```bash
sudo a2enmod proxy proxy_http headers rewrite ssl
sudo cp docker/apache2.conf /etc/apache2/sites-available/ima-pms.conf
sudo a2ensite ima-pms.conf
sudo apache2ctl configtest && sudo systemctl reload apache2
sudo certbot --apache -d securehotelapp.com -d www.securehotelapp.com -d api.securehotelapp.com
```

---

## Project Rules & Docs
- [`How_To_Work_with_application.md`](./How_To_Work_with_application.md) — Plain-English training guide for junior staff and developers (URLs, logins, Postman, API keys, troubleshooting).
- [`AI_AGENT_INTEGRATION.md`](./AI_AGENT_INTEGRATION.md) — AI Reservation Agent API reference, `curl` commands, and multi-tenant security.
- [`Developer_Handoff.md`](./Developer_Handoff.md) — Architecture, volume backups, Ubuntu Nginx/Apache2 SSL setup, known code issues, and troubleshooting.
- [`AGENTS.md`](./AGENTS.md) — Mandatory workflow for `graphify` and `codebase-memory` knowledge graphs.
