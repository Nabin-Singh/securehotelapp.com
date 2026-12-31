# How to Work With Ima PMS (`securehotelapp.com`)

A plain-English training guide for **junior hotel staff**, **demo presenters**, and **junior developers**.

---

## 1. What Is This Application? (The Big Picture)

Think of **Ima PMS** as two connected parts working inside **one single Docker container** called `Ima-PMS`:

1. **The Web PMS & Booking Engine (`bookingEnginePms`)**
   - This is the website people click in a browser — login page, dashboard, hotel setup, rooms, rates, guests, bookings, and PDF/Excel invoices.
2. **The API Engine (`ImaHotel`)**
   - This is the "brain" and database behind the scenes. It stores hotels, rooms, prices, bookings, guests, payments, and API keys inside **MariaDB**.
   - Both the Web PMS **and** the **Ima CRM WhatsApp AI Agent** talk to this API.

Everything else (MariaDB database, Redis cache, Nginx router, Gunicorn app servers) runs quietly inside the same `Ima-PMS` container.

---

## 2. Which URL Should I Use?

All **4 base URLs** below work for API calls (like Postman). **Important rule:** Do **not** put a `/` at the very end when typing `base_url` in Postman (otherwise you accidentally get `//api/agent/...`).

| Environment | URL | What It Opens |
| --- | --- | --- |
| **Live Production (Web)** | `https://securehotelapp.com` | Web PMS & Booking Engine (`/admin/` opens **Web** admin) |
| **Live Production (API)** | `https://api.securehotelapp.com` | **Recommended for Postman & Ima CRM** (`/admin/` opens **API** admin) |
| **Local Windows (Web)** | `http://localhost:8101` | Local Web PMS & Booking Engine (`/admin/` opens **Web** admin) |
| **Local Windows (API)** | `http://localhost:8102` | Local API & **API** admin (`/admin/`) |

> **Why are there two `/admin/` pages?**
> - `.../8101/admin/` or `https://securehotelapp.com/admin/` → manages Web PMS local Django accounts (**log in with Username**, e.g. `superadmin`).
> - `.../8102/admin/` or `https://api.securehotelapp.com/admin/` → manages Hotels, Chains, Staff Access, Bookings, Guests, and **Partner API Keys** (**log in with Email**, e.g. `superadmin@securehotelapp.com`).

> **Why should I NOT open `http://209.182.233.75/`?**
> That server hosts 35+ websites. Opening the raw IP address does not know which website you want (and HTTPS on a raw IP always shows a browser warning). Always use **`https://securehotelapp.com`** or **`https://api.securehotelapp.com`**.

---

## 3. Demo Logins & What Each Role Means

All demo accounts currently share the initial password **`9871192979@securehotel`** *(rotate this before onboarding real paying clients)*.

| Role | Email (Web PMS & API Admin) | Web Admin Username | Can See Grand Heritage Resort? | Main Job |
| --- | --- | --- | --- | --- |
| **Super Admin** | `superadmin@securehotelapp.com` | `superadmin` | Yes (sees **all** hotels) | Full control, creates Partner API Keys, assigns staff to hotel chains |
| **Hotel Chain Owner** | `owner@grandheritageresort.demo` | `owner` | Yes (owns the chain) | Manages the hotel group, properties, taxes, payments, reports |
| **Property Manager** | `manager@grandheritageresort.demo` | `manager` | Yes (assigned staff) | Manages room types, rates, meal plans, amenities, terms, invoices |
| **Front Desk / Receptionist** | `frontdesk@grandheritageresort.demo` | `frontdesk` | Yes (assigned staff) | Daily bookings, check-in/out, room assignments, guest profiles |
| **Reservations Agent** | `reservations@grandheritageresort.demo` | `reservations` | Yes (assigned staff) | Availability checks, rate inquiries, new bookings, guest details |
| **Accountant / Finance** | `accounts@grandheritageresort.demo` | `accounts` | Yes (assigned staff) | Confirmed/pending payments, tax reports, PDF/Excel invoices |

---

## 4. Guide for Junior Staff & Demo Presenters

### Step 1: Log In
1. Go to **`https://securehotelapp.com/authentication/login/`** (or `http://localhost:8101/authentication/login/` locally).
2. Enter your **Email** (e.g., `owner@grandheritageresort.demo` or `frontdesk@grandheritageresort.demo`) and password.
3. You land on the **Dashboard**.

### Step 2: Explore the Pre-Filled Demo Resort
The demo property is **Grand Heritage Resort** (4-star luxury resort, **Jim Corbett Choi**, Uttarakhand · website `https://grandheritageresort.demo`), inside the **Grand Heritage Group** chain:

- **Property Chain:** `/propertyChain/chainDetails/` → shows `Grand Heritage Group`
- **Properties:** `/property/propertyChainDetails/` → click to view `Grand Heritage Resort` (20 rooms, 5 floors, check-in `2:00 PM`, check-out `11:00 AM`, 4 add-on services including Airport Transfer & Jeep Safari)
- **Room Categories (5 categories × 4 rooms each = 20 rooms):**
  1. `Cheetal Room` (`101–104`) — base ₹7,500
  2. `Sambar Room` (`201–204`) — base ₹8,800
  3. `Leopard Room` (`301–304`) — base ₹10,500
  4. `Tusker Room` (`401–404`) — base ₹12,500
  5. `Tiger Suites` (`501–504`) — base ₹16,500
- **Rates & Taxes:** Mon–Sun weekday/weekend rates for `EP`, `CP`, `MAP`, `AP` meal plans + GST `12%` / `18%`.

### Step 3: Understand the "50% Open Inventory" Demo Data
Right now this PMS calculates free rooms by checking which rooms **do not** have a booking on those dates. So for the demo:
- Rooms ending in `03` and `04` (2 of 4 in every category = **10 rooms**) have **"Demo Hold"** bookings across Jan–Dec 2027.
- Rooms ending in `01` and `02` (**10 rooms = 50%**) stay **open** to sell in demos.
- There are also **6 sample guest stays** (4 paid, 2 pending) so payment lists and PDF/Excel invoices have realistic data to show.

> **Do not delete the `demo.hold.*` bookings** unless you want 100% of rooms to become open again.

### Step 4: How a WhatsApp AI Booking Appears
When the Ima CRM AI agent books a room for a customer:
1. It creates the **Guest** (name, phone, email, and special requests like *"Ground floor room if possible | Child ages: 6 | Add-ons: Station / Airport Transfer"*).
2. It assigns a free **Room Number** (preferring lower floors when the guest asks for ground floor).
3. It creates a **50% advance pending payment** (`AI Agent (50% Advance Pending)`).
4. Once the customer pays the advance link, Ima CRM marks it **`AI Agent (Confirmed)`**.
5. If cancelled, the room is **immediately released** and becomes available again.

---

## 5. Guide for Junior Developers

### A. Running Locally on Windows (Docker Desktop)
```powershell
# Start or rebuild after code changes
docker compose up --build -d

# Check container health (wait until it says "(healthy)")
docker ps --filter "name=Ima-PMS"

# Check all 5 internal services (all should say RUNNING)
docker exec -it Ima-PMS supervisorctl status

# Watch live logs
docker logs -f Ima-PMS

# Stop cleanly (data stays safe inside Docker volumes)
docker compose down
```

### B. Testing the AI Agent API in Postman
1. Open **Postman** → **Import** → choose [`postman/Ima-PMS-AI-Agent.postman_collection.json`](./postman/Ima-PMS-AI-Agent.postman_collection.json).
2. Click the collection name → **Variables** tab → fill in:
   - `base_url`: `https://api.securehotelapp.com` *(production)* or `http://localhost:8102` *(local)* — **no trailing slash!**
   - `api_key`: your `IMA_CRM_API_KEY` from `.env`
   - `api_secret`: your `IMA_CRM_API_SECRET` from `.env`
   - `auth_email`: `owner@grandheritageresort.demo` *(only needed for JWT requests `00` and `08`)*
   - `auth_password`: password *(only needed for JWT requests `00` and `08`)*
3. Send requests in order (`01` → `07`). Postman automatically saves `room_type_id`, `service_id`, and `booking_id` between steps!
4. Run `03b` to verify unauthorized discounts are blocked (`400`), and `09` to verify wrong secrets are blocked (`401`).

Full `curl` examples and JSON specs are in [`AI_AGENT_INTEGRATION.md`](./AI_AGENT_INTEGRATION.md).

### C. Giving a New Company API Access (Multi-Tenant Safety)
Never share **Ima CRM's** master key with another company! Instead:
1. Open **`https://api.securehotelapp.com/admin/`** as `superadmin@securehotelapp.com`.
2. Go to **Partner API Clients** → **Add Partner API Client**.
3. Type the company name (e.g., `Sunrise Travels`).
4. **LEAVE `Access all hotels` UNCHECKED!** *(Only Ima CRM should have this checked.)*
5. Select only their **Allowed chains** and/or **Allowed hotels**.
6. Click **Save** → **copy the `X-API-Key` and `X-API-Secret` from the yellow warning banner right away** (the secret is hashed and shown **only once**).
7. If a key leaks: open the client and uncheck **Is active** (or use **Rotate API Secret**). It takes effect immediately with zero restart.

If Company A tries to access Company B's hotel or booking, the API automatically blocks them with **`HTTP 403 Forbidden`**.

### D. Giving a New Staff User Access to a Hotel Chain
1. Open **`https://api.securehotelapp.com/admin/`** as `superadmin@securehotelapp.com`.
2. Go to **Hotel Chains** → open the chain (e.g., `Grand Heritage Group`).
3. Move the staff user into **`Staff users`** and click **Save**.
4. That user will now see the chain and its hotels at `/propertyChain/chainDetails/` (and via `/api/agent/` JWT calls), while still being blocked from other companies' chains.

### E. Updating the Live Server (`209.182.233.75`)
> **Safety rule:** This server also runs `gtm-live` and `gtm-preview` containers. **Never** run `docker system prune -a` or touch ports `9080`/`9081`. Only work inside `/var/www/securehotelapp.com`.

```bash
cd /var/www/securehotelapp.com
# After uploading modified files (or git pull):
docker compose up --build -d
docker ps --filter "name=Ima-PMS"
docker exec -it Ima-PMS supervisorctl status
```

### F. Mandatory Developer Rule After Editing Code
This repository has two local knowledge graphs (`graphify` and `codebase-memory`). After meaningful code changes, run:
```powershell
graphify update .
```
And re-index `codebase-memory` (`mode: "fast"`). See [`AGENTS.md`](./AGENTS.md) for details.

---

## 6. Golden Rules (Do's & Don'ts)

| Do ✅ | Don't ❌ |
| --- | --- |
| Always use `https://securehotelapp.com` & `https://api.securehotelapp.com` in production | Don't put a trailing `/` on Postman `base_url` |
| Always keep `.env` private (never commit to Git or share in public chats) | Don't share Ima CRM's master `api_key`/`api_secret` with outside companies |
| Always let the API calculate rates, GST, and 50% advance (`POST /api/agent/quote/`) | Don't let the AI/LLM invent room prices, discounts, or tax math |
| Rotate default passwords (`9871192979@securehotel`) before live guest go-live | Don't run `docker compose down -v` on production (it **wipes** all databases!) |
| Back up MariaDB before major changes (see [`Developer_Handoff.md`](./Developer_Handoff.md)) | Don't touch `gtm-live` or `gtm-preview` on `209.182.233.75` |

---

## 7. Quick Troubleshooting

| Problem | What to Check / Fix |
| --- | --- |
| Logged-in staff user sees **0 hotels** | Check they are added to `Staff users` on the `HotelChain` in `.../admin/hotelchain/hotelchain/` |
| Postman returns **`401 Unauthorized`** | Check **both** `X-API-Key` and `X-API-Secret` are set, key is active, and no extra spaces |
| Postman returns **`403 Forbidden`** | Key/user does not have permission for that `hotel_id`, `booking_id`, or `scope` |
| Postman URL shows **`//api/agent/...`** | Remove trailing `/` from `base_url` variable |
| WhatsApp room image link shows `localhost` | Make sure `BASE_URL=https://api.securehotelapp.com` in server `.env`, then run `docker compose up -d` |
| Container shows `502` or `503` right after restart | Wait ~20–30 seconds for MariaDB, migrations, and Gunicorn to finish booting, then refresh |
| Need to check internal services | `docker exec -it Ima-PMS supervisorctl status` |

---

## 8. Related Documentation
- [`README.md`](./README.md) — Quick start, ports, user table, and Apache2 summary
- [`AI_AGENT_INTEGRATION.md`](./AI_AGENT_INTEGRATION.md) — Full AI agent API reference, `curl` examples & guardrails
- [`Developer_Handoff.md`](./Developer_Handoff.md) — Architecture, backups, known legacy bugs, and troubleshooting
- [`AGENTS.md`](./AGENTS.md) — Knowledge graph workflow rules (`graphify` & `codebase-memory`)
