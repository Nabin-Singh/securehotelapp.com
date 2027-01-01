# AI Reservation Agent Integration Guide (`Ima PMS` ↔ `Ima CRM`)

This document is for the AI/backend engineer integrating the **Ima CRM WhatsApp / Voice AI Reservation Agent** (and external partner companies) with **Ima PMS (`ImaHotel` REST API)** via the multi-tenant `/api/agent/` endpoints.

---

## 1. Base URLs & Authentication

| Environment | Base URL (via main port `8101`) | Dedicated API Port (`8102`) |
| --- | --- | --- |
| **Local (Windows Docker)** | `http://localhost:8101/api/agent` | `http://localhost:8102/api/agent` |
| **Production (`209.182.233.75`)** | `http://209.182.233.75:8101/api/agent` | `http://209.182.233.75:8102/api/agent` |
| **Production (HTTPS Domain)** | `https://securehotelapp.com/api/agent` | `https://api.securehotelapp.com/api/agent` |

> **Critical for WhatsApp images:** Set `BASE_URL` in `.env` to your **publicly reachable origin** (e.g., `http://209.182.233.75:8101` or `https://api.securehotelapp.com`). All `image_url`, `logo_url`, and `banner_url` fields are built from `BASE_URL`.

### Multi-Tenant Authentication (IMPLEMENTED)
Every `/api/agent/` endpoint requires **one** of:

1. **Recommended — Partner API Key + Secret (`PartnerAPIClient` DB table):**
   ```http
   X-API-Key: <imapms_live_...>
   X-API-Secret: <sec_...>
   ```
   - Both headers are **mandatory** together (sending only `X-API-Key` returns **`HTTP 401`**).
   - Secrets are stored as **PBKDF2 hashes** (`api_secret_hash`), never plaintext.
   - **Ima CRM** (`access_all_hotels=True`) can access **all hotels/resorts across all chains**.
   - **External companies** (`access_all_hotels=False`) can access **only** their assigned `allowed_hotels` / `allowed_chains` — accessing any other hotel or booking returns **`HTTP 403 Forbidden`**.
   - Manage keys, rotate secrets, and revoke compromised clients instantly in Django Admin: **`http://<host>:8102/admin/ai_agent/partnerapiclient/`**.

2. **Alternative — SimpleJWT User Token:**
   Obtain via `POST /api/token/` (`{"email":"owner@grandheritageresort.demo","password":"..."}`), then send:
   ```http
   Authorization: Token <access_token>
   ```
   *(Uses `Token`, NOT `Bearer`, per `SIMPLE_JWT['AUTH_HEADER_TYPES']`.)*
   - Django `is_superuser` accesses **all** hotels; other users access **only** hotels where `hotel_chain.user == request.user` (otherwise **`HTTP 403 Forbidden`**).

---

## 2. Standard Response Envelope

```json
{
  "success": true,
  "status_code": 200,
  "message": "Human-readable status",
  "data": { ... },
  "error": ""
}
```

| HTTP Code | Meaning |
| --- | --- |
| `200` / `201` | Success / Reservation created |
| `400` | Validation error or policy block (e.g., unauthorized `discount_pct`) |
| `401` | Missing/invalid `X-API-Key` + `X-API-Secret`, expired/revoked key, or invalid JWT |
| `403` | Valid key/JWT, but **not authorized** for that `hotel_id`, `booking_id`, or `scope` |
| `404` | Hotel / room type / booking not found |
| `409` | Rooms sold out concurrently during atomic reservation |

---

## 3. Mapping the Priya ↔ Rahul Call to API Calls

| Conversation Turn | Tool Call | Why |
| --- | --- | --- |
| Greeting / resort info, check-in/out times, add-on services | `GET /api/agent/property/?hotel_id=1` | Fetch hotel profile, star rating, policies, airport transfer cost, meal plans, GST slabs |
| *"12 Feb – 15 Feb, 2 adults, 1 child age 6"* | `GET /api/agent/availability/?hotel_id=1&check_in=2027-02-12&check_out=2027-02-15&adults=2&children=1&child_ages=6&meal_plan=CP` | Returns only available room types, images, inclusions, child policy, and **exact weekday-aware INR quote + GST + 50% advance** |
| *"Can you give a discount?"* | Check `policies.discount_policy` in response | Server enforces `AGENT_MAX_DISCOUNT_PCT` (default `0%`) and supplies the approved perk (`complimentary_perk_option`) |
| *"Add airport pickup / extra mattress. Total?"* | `POST /api/agent/quote/` | Deterministic server-side calculation (room nights + extra mattress + GST + services payable at resort + 50% advance) |
| *"Okay, let's book it (ground floor if possible)"* | `POST /api/agent/reserve/` | **Single atomic DB transaction** with row-level lock (prevents double-booking), prefers ground-floor rooms, stores `Guest` + `Booking` + 50% pending `OrderDetail` |
| Payment gateway webhook received in Ima CRM | `POST /api/agent/bookings/<booking_id>/confirm-payment/` | Marks `OrderDetail.has_paid = true`, sets booking to `AI Agent (Confirmed)`, stores `payment_ref` |
| *"What's my booking status / cancel?"* | `GET /api/agent/bookings/<booking_id>/` · `POST /api/agent/bookings/<booking_id>/cancel/` | Live status + exact cancellation penalty (`0` if ≥ 7 days before check-in, else 1 night) + releases room immediately |

---

## 4. `curl` Examples (All 7 Endpoints)

Set these variables once:
```bash
export BASE_URL="http://localhost:8101"
export API_KEY="<IMA_CRM_API_KEY>"
export API_SECRET="<IMA_CRM_API_SECRET>"
```
*(In PowerShell, use `curl.exe` and `$env:VAR`.)*

### 4.1 Optional: Get JWT Token
```bash
curl -sS -X POST "$BASE_URL/api/token/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "owner@grandheritageresort.demo",
    "password": "<PASSWORD>"
  }'
```

### 4.2 `GET /api/agent/property/` (scope: `read`)
```bash
curl -sS -X GET "$BASE_URL/api/agent/property/?hotel_id=1" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET"
```

### 4.2b `GET /api/agent/media/` — Hotel & Room Images (LLM Tool Calling, scope: `read`)
Use this endpoint when a guest asks *"show me the image of Cheetal Room"* **without** providing dates or meal plans. Returns `property_images[]` (`banner`, `logo`) and `room_images[]` with both `image_url` and ready-to-render `markdown_image`.

```bash
# All hotel + room images
curl -sS -X GET "$BASE_URL/api/agent/media/?hotel_id=1" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET"

# Filter by room_name (case-insensitive substring) or room_type_id
curl -sS -G "$BASE_URL/api/agent/media/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET" \
  --data-urlencode "hotel_id=1" \
  --data-urlencode "room_name=Cheetal"
```

### 4.3 `GET /api/agent/availability/` (scope: `read`)
> **Friendly `meal_plan` names supported:** Accepts canonical codes (`EP`, `CP`, `MAP`, `AP`) **and** natural phrases (`"Room Only"`, `"Breakfast only"`, `"Bed & Breakfast"`, `"Half board"`, `"Full board"`, `"All meals"`). Unknown values return **`HTTP 400`** instead of falling back to base rates.
```bash
curl -sS -G "$BASE_URL/api/agent/availability/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET" \
  --data-urlencode "hotel_id=1" \
  --data-urlencode "check_in=2027-02-12" \
  --data-urlencode "check_out=2027-02-15" \
  --data-urlencode "adults=2" \
  --data-urlencode "children=1" \
  --data-urlencode "child_ages=6" \
  --data-urlencode "num_rooms=1" \
  --data-urlencode "meal_plan=CP"
```

### 4.4 `POST /api/agent/quote/` (scope: `quote`)
```bash
curl -sS -X POST "$BASE_URL/api/agent/quote/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET" \
  -H "Content-Type: application/json" \
  -d '{
    "hotel_id": 1,
    "room_type_id": 1,
    "check_in": "2027-02-12",
    "check_out": "2027-02-15",
    "adults": 2,
    "children": 1,
    "child_ages": [6],
    "num_rooms": 1,
    "extra_mattress_count": 0,
    "meal_plan": "CP",
    "service_ids": [4],
    "discount_pct": 0
  }'
```

### 4.5 `POST /api/agent/reserve/` (scope: `reserve`)
```bash
curl -sS -X POST "$BASE_URL/api/agent/reserve/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET" \
  -H "Content-Type: application/json" \
  -d '{
    "hotel_id": 1,
    "room_type_id": 1,
    "check_in": "2027-02-12",
    "check_out": "2027-02-15",
    "adults": 2,
    "children": 1,
    "child_ages": [6],
    "num_rooms": 1,
    "extra_mattress_count": 0,
    "meal_plan": "CP",
    "service_ids": [4],
    "complimentary_perk": "Complimentary dinner once during stay",
    "special_requests": "Room on the ground floor if possible",
    "guest": {
      "first_name": "Rahul",
      "last_name": "Sharma",
      "phone": "9811223344",
      "email": "rahul.sharma@example.com"
    }
  }'
```

### 4.6 `GET /api/agent/bookings/<booking_id>/` (scope: `read`)
```bash
curl -sS -X GET "$BASE_URL/api/agent/bookings/127/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET"
```

### 4.7 `POST /api/agent/bookings/<booking_id>/confirm-payment/` (scope: `confirm_payment`)
```bash
curl -sS -X POST "$BASE_URL/api/agent/bookings/127/confirm-payment/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET" \
  -H "Content-Type: application/json" \
  -d '{
    "payment_ref": "pay_Rzp123456789"
  }'
```

### 4.8 `POST /api/agent/bookings/<booking_id>/cancel/` (scope: `cancel`)
```bash
curl -sS -X POST "$BASE_URL/api/agent/bookings/127/cancel/" \
  -H "X-API-Key: $API_KEY" \
  -H "X-API-Secret: $API_SECRET"
```

---

## 5. Postman Collection

Import **[`postman/Ima-PMS-AI-Agent.postman_collection.json`](./postman/Ima-PMS-AI-Agent.postman_collection.json)**:
1. Open Postman → **Import** → select `postman/Ima-PMS-AI-Agent.postman_collection.json`.
2. Open the collection's **Variables** tab and fill in:
   - `base_url` → `http://localhost:8101` (or `http://209.182.233.75:8101`)
   - `api_key` → your `IMA_CRM_API_KEY`
   - `api_secret` → your `IMA_CRM_API_SECRET`
   - `auth_password` → only needed if testing JWT requests (`00` & `08`)
3. Click **Send** sequentially (`01` → `07`). Built-in **Tests** scripts automatically save `jwt_token`, `room_type_id`, `service_id`, and `booking_id`.

---

## 6. Managing Partner API Keys in Django Admin

Open **`http://<host>:8102/admin/`** (log in with `superadmin@securehotelapp.com`) → **Partner API Clients**:

- **For Ima CRM (All Hotels):** Seeded automatically on container startup when `IMA_CRM_API_KEY` and `IMA_CRM_API_SECRET` are set in `.env` (`access_all_hotels=True`).
- **For Any External Company (Scoped to Own Hotel(s)):**
  1. Click **Add Partner API Client**.
  2. Enter `Name` (e.g., `XYZ Travel Agency`).
  3. Leave **`Access all hotels` UNCHECKED**.
  4. Move only their allowed chain(s) into **Allowed chains** and/or hotel(s) into **Allowed hotels**.
  5. Adjust `Scopes` if needed (default: `read,quote,reserve,confirm_payment,cancel`).
  6. Click **Save** — copy the generated **`X-API-Key`** and **`X-API-Secret`** immediately from the top warning banner (the secret is hashed and **shown only once**).
- **Rotate secret:** Select the client → Action: **Rotate API Secret** → copy the new secret from the banner.
- **Revoke instantly:** Uncheck **Is active** (or run Action **Revoke selected API clients**) → takes effect immediately with zero restart.

---

## 7. Policy Configuration (`.env`)

```ini
IMA_CRM_API_KEY=imapms_live_...
IMA_CRM_API_SECRET=sec_...
AGENT_DEFAULT_CURRENCY=INR
AGENT_CHILD_FREE_MAX_AGE=8
AGENT_ADVANCE_PERCENT=50
AGENT_FREE_CANCEL_DAYS=7
AGENT_MAX_DISCOUNT_PCT=0
AGENT_COMPLIMENTARY_PERK=Complimentary dinner once during stay (for eligible bookings, subject to management approval)
```

---

## 8. Recommended System Prompt Guardrails for the AI Agent

1. **Never calculate totals, GST, or 50% advances yourself** — always call `/api/agent/availability/` or `/api/agent/quote/`.
2. **Never promise unauthorized discounts** — check `policies.discount_policy`; offer `complimentary_perk_option` when `discount_allowed` is `false`.
3. **Always collect `child_ages`** when `children > 0`.
4. **Always read back guest name, mobile, email, dates, room type, total incl. GST, advance due, and cancellation policy** before calling `/api/agent/reserve/`.
5. **Handle `HTTP 409`** gracefully by re-calling `/api/agent/availability/` and suggesting alternative room types.
6. **Send `image_url`** directly on WhatsApp — never invent image URLs.
7. **Always mention check-in (`2:00 PM`), check-out (`11:00 AM`), and valid government photo ID requirement**.
8. **Confirm asynchronously** — do NOT tell the guest the room is confirmed until `confirm-payment/` succeeds after payment webhook verification.
