# AI Reservation Agent Integration Guide (`Ima PMS` ↔ `Ima CRM`)

This document is for the AI/backend engineer integrating the **Ima CRM WhatsApp / Voice AI Reservation Agent** with **Ima PMS (`ImaHotel` REST API)** via the dedicated `/api/agent/` endpoints.

---

## 1. Base URLs & Authentication

| Environment | Base URL (via main port `8101`) | Dedicated API Port (`8102`) |
| --- | --- | --- |
| **Local (Windows Docker)** | `http://localhost:8101/api/agent/` | `http://localhost:8102/api/agent/` |
| **Production (`209.182.233.75`)** | `http://209.182.233.75:8101/api/agent/` | `http://209.182.233.75:8102/api/agent/` |
| **Production (HTTPS Domain)** | `https://securehotelapp.com/api/agent/` | `https://api.securehotelapp.com/api/agent/` |

> **Critical for WhatsApp images:** Set `BASE_URL` in `.env` to your **publicly reachable origin** (e.g., `http://209.182.233.75:8101` or `https://api.securehotelapp.com`). All `image_url`, `logo_url`, and `banner_url` fields are built from `BASE_URL`.

### Authentication (All `/api/agent/` endpoints require auth)
Choose **one** of two supported headers:

1. **Recommended for Ima CRM (Server-to-Server API Key):**
   ```http
   X-API-Key: <AGENT_API_KEY from server .env>
   ```
2. **Alternative (SimpleJWT token):**
   Obtain via `POST /api/token/` (`{"email":"reservations@securehotelapp.com","password":"..."}`), then send:
   ```http
   Authorization: Token <access_token>
   ```
   *(Note: this PMS uses `Token`, NOT `Bearer`, as configured in `SIMPLE_JWT['AUTH_HEADER_TYPES']`.)*

Unauthenticated requests return **`HTTP 401`**.

---

## 2. Standard Response Envelope

Every endpoint returns:
```json
{
  "success": true,
  "status_code": 200,
  "message": "Human-readable status",
  "data": { ... },
  "error": ""
}
```

---

## 3. Mapping the Priya ↔ Rahul Call to API Calls

| Conversation Turn | Tool Call | Why |
| --- | --- | --- |
| Greeting / resort info, check-in/out times, add-on services | `GET /api/agent/property/?hotel_id=1` | Fetch hotel profile, star rating, policies, airport transfer cost, meal plans, GST slabs |
| *"12 Feb – 15 Feb, 2 adults, 1 child age 6"* | `GET /api/agent/availability/?hotel_id=1&check_in=2027-02-12&check_out=2027-02-15&adults=2&children=1&child_ages=6&meal_plan=CP` | Returns only available room types, images, inclusions, child policy, and **exact weekday-aware INR quote + GST + 50% advance** |
| *"Can you give a discount?"* | Check `policies.discount_policy` in response | Server enforces `AGENT_MAX_DISCOUNT_PCT` (default `0%`) and supplies the approved perk (`complimentary_perk_option`) so the AI never promises unauthorized discounts |
| *"Add airport pickup / extra mattress. Total?"* | `POST /api/agent/quote/` | Deterministic server-side calculation (room nights + extra mattress + GST + services payable at resort + 50% advance) |
| *"Okay, let's book it (ground floor if possible)"* | `POST /api/agent/reserve/` | **Single atomic DB transaction** with row-level lock (prevents double-booking), prefers ground-floor rooms when requested, stores `Guest` + `Booking` + 50% pending `OrderDetail` |
| Payment gateway webhook received in Ima CRM | `POST /api/agent/bookings/<booking_id>/confirm-payment/` | Marks `OrderDetail.has_paid = true`, sets booking to `AI Agent (Confirmed)`, stores `payment_ref` |
| *"What's my booking status / cancel?"* | `GET /api/agent/bookings/<booking_id>/` · `POST /api/agent/bookings/<booking_id>/cancel/` | Live status + exact cancellation penalty calculation (`0` if ≥ 7 days before check-in, else 1 night) + releases room immediately |

---

## 4. Endpoint Reference

### 4.1 `GET /api/agent/property/`
**Query params:** `hotel_id` (default `1`)

Returns hotel name, star rating, description, contact info, address, `logo_url`, `banner_url`, property `amenities`, `add_on_services` (`id`, `name`, `description`, `cost`, `payment_timing: "payable_at_resort"`), `meal_plans`, `rate_mappings`, `taxes`, and `policies` (`check_in_label`, `check_out_label`, `child_policy`, `cancellation_policy`, `payment_policy`, `discount_policy`, `id_requirement`).

---

### 4.2 `GET /api/agent/availability/`
**Query params:**
| Param | Required | Default | Example |
| --- | --- | --- | --- |
| `hotel_id` | No | `1` | `1` |
| `check_in` | **Yes** | — | `2027-02-12` (`YYYY-MM-DD`) |
| `check_out` | **Yes** | — | `2027-02-15` (`YYYY-MM-DD`) |
| `adults` | No | `2` | `2` |
| `children` | No | `0` | `1` |
| `child_ages` | No | `""` | `6` (comma-separated, e.g. `4,10`) |
| `num_rooms` | No | `1` | `1` |
| `meal_plan` | No | `CP` | `EP` / `CP` / `MAP` / `AP` |
| `rate_mapping_id` | No | BAR | `1` |

**Returns:** `available_room_types[]`, each with:
- `room_type_id`, `name`, `description`, `image_url`, `room_size`, `max_adults`, `max_children`, `max_pax`, `base_occupancy`
- `amenities[]`, `meal_plans[]`, `inclusions[]`, `terms_and_cancellation[]`
- `available_rooms_count`, `fits_requested_occupancy`
- `quote`: itemized night-by-night weekday rates, `taxable_amount`, `gst_percent`, `gst_amount`, `total_incl_tax`, `advance_percent`, `advance_amount`, `balance_at_checkin`

---

### 4.3 `POST /api/agent/quote/`
**Request body:**
```json
{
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
}
```
Returns `400` if `discount_pct` exceeds `AGENT_MAX_DISCOUNT_PCT` (along with the approved complimentary perk note).
`selected_services` (e.g., airport transfer) are listed separately as `services_payable_at_resort` so they are **not** mixed into the 50% room advance.

---

### 4.4 `POST /api/agent/reserve/`
**Request body:**
```json
{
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
  "special_requests": "Ground floor room if possible",
  "guest": {
    "first_name": "Rahul",
    "last_name": "Sharma",
    "phone": "9811223344",
    "email": "rahul.sharma@example.com"
  }
}
```

**Success response (`HTTP 201`):**
```json
{
  "success": true,
  "status_code": 201,
  "message": "Reservation created (pending advance payment)",
  "data": {
    "booking_ref": "AI-A1B2C3D4",
    "payment_status": "PENDING_ADVANCE",
    "payment_link": null,
    "guest_id": 25,
    "order_id": 7,
    "bookings": [{ "booking_id": 127, "room_number": 101 }],
    "hotel_name": "Grand Heritage Resort",
    "room_type": "Cheetal Room",
    "ground_floor_requested": true,
    "quote": {
      "room_subtotal": 25800,
      "taxable_amount": 25800,
      "gst_percent": 18.0,
      "gst_amount": 4644,
      "total_incl_tax": 30444,
      "advance_percent": 50,
      "advance_amount": 15222,
      "balance_at_checkin": 15222,
      "services_payable_at_resort": 3500
    }
  }
}
```

**Double-booking protection:** Uses `transaction.atomic()` + `select_for_update()` on the `Hotel` row. If inventory runs out concurrently, returns **`HTTP 409 Conflict`**.

> **Payment link flow:** `ImaHotel` returns `payment_link: null` and `advance_amount`. Your **Ima CRM** orchestrator creates the Razorpay/Stripe/UPI payment link for `data.quote.advance_amount`, sends it to the guest on WhatsApp, and calls `confirm-payment/` once paid.

---

### 4.5 `GET /api/agent/bookings/<booking_id>/`
Returns live booking details, guest info, `payment.status` (`PENDING_ADVANCE` or `CONFIRMED`), and `cancellation_preview` (`penalty_amount`, `note`).

---

### 4.6 `POST /api/agent/bookings/<booking_id>/confirm-payment/`
```json
{ "payment_ref": "pay_Rzp123456789" }
```
Marks `OrderDetail.has_paid = true`, records `payment_ref`, and updates booking status to `AI Agent (Confirmed)`.

---

### 4.7 `POST /api/agent/bookings/<booking_id>/cancel/`
Computes cancellation penalty from `AGENT_FREE_CANCEL_DAYS` (`0` if cancelled ≥ 7 days before check-in, else average 1 night taxable charge), deletes the booking row, and immediately frees the room number in live availability.

---

## 5. Policy Configuration (`.env`)

All rules returned to the AI agent are configurable **without code changes**:

```ini
AGENT_API_KEY=<generate-strong-random-key>
AGENT_DEFAULT_CURRENCY=INR
AGENT_CHILD_FREE_MAX_AGE=8
AGENT_ADVANCE_PERCENT=50
AGENT_FREE_CANCEL_DAYS=7
AGENT_MAX_DISCOUNT_PCT=0
AGENT_COMPLIMENTARY_PERK=Complimentary dinner once during stay (for eligible bookings, subject to management approval)
```

---

## 6. Recommended System Prompt Guardrails for the AI Agent

1. **Never calculate totals, GST, or 50% advances yourself** — always call `/api/agent/availability/` or `/api/agent/quote/` and read the exact numbers returned.
2. **Never promise unauthorized discounts** — inspect `policies.discount_policy`; when `discount_allowed` is `false`, offer `complimentary_perk_option` instead.
3. **Always collect `child_ages`** when `children > 0` so the free-child vs extra-mattress rule is applied accurately.
4. **Always read back guest name, mobile, email, dates, room type, total incl. GST, advance due, and cancellation policy** before calling `/api/agent/reserve/`.
5. **Handle `HTTP 409`** gracefully by re-calling `/api/agent/availability/` and suggesting alternative room types.
6. **Send `image_url`** directly as a WhatsApp media message when introducing rooms — never invent external image URLs.
7. **Always note check-in (`2:00 PM`), check-out (`11:00 AM`), and valid government photo ID requirement** in the reservation summary.
8. **Mark payment confirmation asynchronously** — do NOT tell the guest the room is confirmed until `confirm-payment/` succeeds after webhook verification.
