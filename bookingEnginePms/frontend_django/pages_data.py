# -*- encoding: utf-8 -*-
"""
Structured SEO/AEO/GEO content for Ima-PMS Product and Solution pages.

Copy rules enforced across every entry:
- Simple English, short specific sentences written to a hotel owner.
- Every feature explains what it does and gives a concrete front desk example.
- No banned marketing buzzwords.
- No em dashes, en dashes, or middle dots. Use single hyphens (-) only.
- No invented numbers, clients, quotes, awards, or unverified integrations.
  Missing facts are explicitly marked [TO CONFIRM].
"""

SITE_ORIGIN = 'https://securehotelapp.com'
IMAGE_CREDIT = 'Image credit: Original editorial illustration created for Ima-PMS.'

PRODUCT_NAV = [
    {'slug': 'property-management-system', 'label': 'Property Management System', 'url': '/product/property-management-system/'},
    {'slug': 'channel-manager', 'label': 'Channel Manager', 'url': '/product/channel-manager/'},
    {'slug': 'booking-engine', 'label': 'Booking Engine', 'url': '/product/booking-engine/'},
    {'slug': 'marketplace', 'label': 'Marketplace', 'url': '/product/marketplace/'},
    {'slug': 'revenue-management', 'label': 'Revenue Management', 'url': '/product/revenue-management/'},
    {'slug': 'payments-and-reporting', 'label': 'Payments and Reporting', 'url': '/product/payments-and-reporting/'},
]

SOLUTION_NAV = [
    {'slug': 'hotels-and-resorts', 'label': 'Hotels & Resorts', 'url': '/solutions/hotels-and-resorts/'},
    {'slug': 'hostels', 'label': 'Hostels', 'url': '/solutions/hostels/'},
    {'slug': 'bnbs-and-inns', 'label': 'B&Bs and Inns', 'url': '/solutions/bnbs-and-inns/'},
    {'slug': 'vacation-rentals', 'label': 'Vacation Rentals', 'url': '/solutions/vacation-rentals/'},
    {'slug': 'groups', 'label': 'Groups', 'url': '/solutions/groups/'},
]

PAGES = {
    # =========================================================================
    # PRODUCT PAGES (6)
    # =========================================================================
    'property-management-system': {
        'section': 'product',
        'section_label': 'Product',
        'slug': 'property-management-system',
        'url_path': '/product/property-management-system/',
        'name': 'Property Management System',
        'meta_title': 'Cloud Property Management System (PMS) for India - Ima-PMS',
        'meta_description': 'Run bookings, room assignment, guest profiles, weekday and weekend rates, GST slabs and PDF invoices in your browser. Built for independent hotels, hostels, B&Bs and resorts in India.',
        'eyebrow': 'Product register',
        'h1': 'Cloud property management system for Indian hotels, hostels, B&Bs and resorts.',
        'lead': 'Keep reservations, room numbers, guest notes, meal plans, GST slabs and invoices inside one browser login. Replace scattered notebooks and separate Excel sheets at your front desk.',
        'default_property_type': '',
        'image': 'assets/images/pages/pms-front-desk.jpg',
        'image_alt': 'Warm daylight front desk reception of an independent boutique hotel in India',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Core PMS register',
        'card_pill': 'Live today',
        'card_specs': [
            ('Access', 'Web browser, no local server'),
            ('Properties live today', '5'),
            ('Onboarding time', '24 to 48 hours'),
            ('Support hours', '24 hours'),
        ],
        'features_eyebrow': 'Daily front desk tools',
        'features_heading': 'What the PMS handles every day',
        'features_lead': 'Each tool does a specific reception job. Here is how your team uses it during a real shift.',
        'features': [
            {
                'title': 'Room-level booking and availability',
                'what': 'Create, edit and cancel bookings tied to real room numbers. Open-room checks skip already booked dates so two guests are not assigned to the same room.',
                'example': 'A walk-in asks for a quiet lower-floor room for two nights. Your receptionist checks open room numbers, assigns Room 101 and saves the booking in one view.',
            },
            {
                'title': 'Guest profiles and arrival requests',
                'what': 'Store guest name, phone, email and stay notes directly with the reservation. Every shift sees the same details without digging through chat history.',
                'example': 'A guest requests an extra mattress and early airport pickup over WhatsApp. Morning staff open the profile and see both notes before check-in.',
            },
            {
                'title': 'Property, floor and amenity setup',
                'what': 'Define room categories, room numbers, floors, amenities, add-on services and house terms inside Property Details.',
                'example': 'You add a new family room category on Floor 2 with breakfast included. It appears for booking staff right after you save it.',
            },
            {
                'title': 'Role-based staff logins',
                'what': 'Set up separate logins for owner, property manager, front desk, reservations and accounts. Staff see the properties assigned to them.',
                'example': 'Your accountant logs in to pull invoices and payment status while reception stays focused on bookings and room assignments.',
            },
        ],
        'steps_heading': 'How your front desk moves onto Ima-PMS',
        'steps': [
            ('01', 'Walk through a 30-minute demo', 'We show real booking, rate, GST and invoice screens matched to your property type.'),
            ('02', 'Load rooms, rates and taxes', 'Share your room categories, room numbers, meal plans and GST slabs so we set up the register.'),
            ('03', 'Train staff and go live', 'Create logins for your team and start recording stays. Onboarding takes 24 to 48 hours depending on data availability from the customer side.'),
        ],
        'scope_rows': [
            ('Bookings, room assignment, guest profiles', 'Live today in Ima-PMS web dashboard.'),
            ('Weekday/weekend rates and EP, CP, MAP, AP meal plans', 'Live today inside Rate Setup.'),
            ('GST slabs, PDF room invoices and Excel export', 'Live today inside Tax Setup and Invoices.'),
            ('GST e-invoicing (IRN), C-Form, ID scan, housekeeping app', '[TO CONFIRM] Ask during your demo for required modules.'),
            ('Monthly pricing and free trial', 'Quoted based on property type and room count during the demo. Free trial: [TO CONFIRM].'),
        ],
        'faqs': [
            (
                'What does a cloud property management system do for a hotel in India?',
                'It stores reservations, room numbers, guest notes, room rates, GST tax slabs, payments and invoices in a web browser. Your front desk, manager and owner all work from the same live booking list without installing an office server.',
            ),
            (
                'Can Ima-PMS run both small B&Bs and larger resorts?',
                'Yes. Independent hotels, hostels, B&Bs, resorts and small property groups use the same browser login. You set up your own room categories, room numbers, floors and add-on services.',
            ),
            (
                'How long does it take to move our property onto Ima-PMS?',
                'Onboarding takes 24 to 48 hours depending on data availability from the customer side. Once you share your room list, meal plans and tax slabs, our team walks your staff through daily tasks.',
            ),
            (
                'What support is available if my front desk gets stuck?',
                'Support hours are 24 hours. You can reach us at 011 4558 6499, +91-9871-192-979, +91-9717-043-263 or info@ima-appweb.com, and demo enquiries receive a response within 6 hours.',
            ),
        ],
        'related': ['booking-engine', 'revenue-management', 'payments-and-reporting', 'hotels-and-resorts'],
    },

    'channel-manager': {
        'section': 'product',
        'section_label': 'Product',
        'slug': 'channel-manager',
        'url_path': '/product/channel-manager/',
        'name': 'Channel Manager',
        'meta_title': 'Channel Manager for Indian Hotels - Status & Demo - Ima-PMS',
        'meta_description': 'Learn how central room inventory works inside Ima-PMS and confirm live OTA channel manager status for MakeMyTrip, Goibibo, Booking.com, Agoda and Airbnb during a 30-minute demo.',
        'eyebrow': 'Distribution register',
        'h1': 'Central room inventory and OTA channel manager readiness.',
        'lead': 'Keeping rooms in sync across OTAs prevents double-bookings. We keep our inventory rules inside one database today and confirm live third-party OTA connector availability on your demo call.',
        'default_property_type': '',
        'image': 'assets/images/pages/pms-front-desk.jpg',
        'image_alt': 'Boutique hotel reception desk checking room availability across channels',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Channel sync status',
        'card_pill': 'Verify on demo',
        'card_specs': [
            ('Internal room lock', 'Live inside PMS and API'),
            ('Direct booking sync', 'Live with booking engine'),
            ('OTA connectors', '[TO CONFIRM]'),
            ('Demo duration', '30 minutes'),
        ],
        'features_eyebrow': 'What works today and what we verify',
        'features_heading': 'How Ima-PMS protects your room count',
        'features_lead': 'We do not claim live OTA connections until confirmed for your account. Here is what runs inside Ima-PMS right now.',
        'features': [
            {
                'title': 'Single inventory count for direct and desk bookings',
                'what': 'Walk-ins, phone reservations, web booking engine orders and API agent bookings all read from the same room table inside MariaDB.',
                'example': 'A guest books Room 302 through your direct booking page at night. When reception checks Friday availability next morning, Room 302 is already blocked.',
            },
            {
                'title': 'Atomic booking lock to stop double assignments',
                'what': 'When the reservation API holds a room, it uses a database transaction lock. If two requests hit the last room at the same second, only one succeeds.',
                'example': 'Two families confirm the last weekend suite within seconds. The first gets the room; the second receives a clean sold-out response instead of an overbooking.',
            },
            {
                'title': 'Immediate room release on cancellation',
                'what': 'Cancelling a reservation frees the assigned room number right away so reception can sell it again.',
                'example': 'A corporate guest cancels at 10 am. Your desk sees Room 204 return to open status immediately without editing a separate sheet.',
            },
            {
                'title': 'OTA connector verification before sign-up',
                'what': 'Live two-way sync status for MakeMyTrip, Goibibo, Booking.com, Agoda and Airbnb is [TO CONFIRM] on this page until verified for your property setup.',
                'example': 'During the 30-minute demo, tell us which OTAs bring most of your bookings. We confirm exact connector options and timeline before you commit.',
            },
        ],
        'steps_heading': 'How to confirm OTA setup for your property',
        'steps': [
            ('01', 'List your active OTAs', 'Note whether you sell on MakeMyTrip, Goibibo, Booking.com, Agoda, Airbnb or other sites.'),
            ('02', 'Review live status on demo', 'We verify direct availability, API readiness and exact OTA sync options in 30 minutes.'),
            ('03', 'Pick your launch plan', 'Start with core PMS and direct booking sync immediately, and plan any approved channel links with written confirmation.'),
        ],
        'scope_rows': [
            ('Single room count across PMS, booking engine and API', 'Live today inside Ima-PMS.'),
            ('Atomic lock against double-booking on API reserve', 'Live today on /api/agent/reserve/.'),
            ('MakeMyTrip, Goibibo, Booking.com, Agoda, Airbnb live sync', '[TO CONFIRM] Verified individually during the demo.'),
            ('Third-party rate parity automation', '[TO CONFIRM] Ask during your demo.'),
        ],
        'faqs': [
            (
                'Does Ima-PMS currently sync live with MakeMyTrip, Goibibo or Booking.com?',
                'Live two-way OTA channel manager integrations with MakeMyTrip, Goibibo, Booking.com, Agoda and Airbnb are [TO CONFIRM]. We verify current connector status during your demo rather than making unverified claims online.',
            ),
            (
                'How does Ima-PMS prevent double-bookings between front desk and website?',
                'Both your front desk dashboard and the direct booking engine check the same live room inventory. Reservations made through the API also lock the room inside a single database transaction.',
            ),
            (
                'What happens to room availability when a booking is cancelled?',
                'The assigned room number is released immediately when the booking is cancelled, so your reception team can sell that room again right away.',
            ),
            (
                'Can I discuss custom channel connections during the demo?',
                'Yes. Mention the OTAs or partner tools you rely on in the demo form notes. We respond within 6 hours to schedule your 30-minute walkthrough.',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'marketplace', 'revenue-management'],
    },

    'booking-engine': {
        'section': 'product',
        'section_label': 'Product',
        'slug': 'booking-engine',
        'url_path': '/product/booking-engine/',
        'name': 'Booking Engine',
        'meta_title': 'Direct Hotel Booking Engine for India - Ima-PMS',
        'meta_description': 'Let guests check live room availability, compare meal plans and book directly from your website. Built into Ima-PMS for independent hotels, hostels, B&Bs and resorts in India.',
        'eyebrow': 'Direct bookings register',
        'h1': 'Direct booking engine connected to your live room list.',
        'lead': 'Let guests check open rooms, see weekday and weekend pricing, pick a meal plan and submit a reservation straight from your web page. Reservations land directly inside your Ima-PMS dashboard.',
        'default_property_type': '',
        'image': 'assets/images/pages/operations-desk.jpg',
        'image_alt': 'Hospitality workspace desk with laptop and booking ledger in warm morning light',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Direct booking engine',
        'card_pill': 'Live today',
        'card_specs': [
            ('Availability check', 'Live room dates and rates'),
            ('Meal plans shown', 'EP, CP, MAP, AP'),
            ('Online checkout', 'Stripe live; India gateways supported'),
            ('Demo duration', '30 minutes'),
        ],
        'features_eyebrow': 'Guest-to-desk workflow',
        'features_heading': 'What the booking engine does for owners',
        'features_lead': 'Fewer missed late-night calls and cleaner records for your morning shift.',
        'features': [
            {
                'title': 'Date-based room availability lookup',
                'what': 'Guests choose check-in and check-out dates and see only rooms that are actually free across all nights of their stay.',
                'example': 'A traveller checks Saturday to Monday at 11 pm. They see only open categories instead of sending a WhatsApp message and waiting till morning.',
            },
            {
                'title': 'Transparent rate and meal plan quotes',
                'what': 'Total stay quotes pull weekday/weekend rates, meal plans (EP, CP, MAP, AP) and configured GST slabs straight from your PMS setup.',
                'example': 'A couple compares room-only (EP) versus breakfast-included (CP) prices before booking, so your desk avoids price confusion at check-in.',
            },
            {
                'title': 'Online checkout and advance tracking',
                'what': 'Guests enter contact details and proceed to checkout. Current code supports Stripe, and Indian payment gateways and UPI are supported (active India gateway confirmed on demo).',
                'example': 'A guest pays the advance online and arrives on Friday with their booking and payment status already recorded inside Payment Details.',
            },
            {
                'title': 'Cancellation visibility for your team',
                'what': 'Confirmed and pending reservations sit in the same booking register, so cancellations free the room for new web visitors immediately.',
                'example': 'When a guest cancels a stay two weeks out, the room re-opens on your booking page right away without manual edits.',
            },
        ],
        'steps_heading': 'How to put direct bookings live',
        'steps': [
            ('01', 'Confirm your room photos and descriptions', 'Add clean room categories, amenities, terms and house policies in Property Details.'),
            ('02', 'Set rates, meal plans and GST slabs', 'Enter Monday to Sunday rates so every web quote adds up accurately.'),
            ('03', 'Connect your payment option', 'Confirm Stripe or your active Indian payment gateway/UPI option on the demo, then share your booking link.'),
        ],
        'scope_rows': [
            ('Web availability search and booking form', 'Live today in Ima-PMS.'),
            ('Rate and GST calculation from PMS setup', 'Live today.'),
            ('Stripe checkout integration', 'Live in current codebase.'),
            ('Indian payment gateways and UPI', 'Supported; active India gateway confirmed on demo.'),
            ('Custom website builder / domain white-label', '[TO CONFIRM] Ask during your demo.'),
        ],
        'faqs': [
            (
                'Do direct bookings from the booking engine show up inside Ima-PMS?',
                'Yes. The booking engine reads live open rooms from Ima-PMS and stores reservations in the same booking and payment registers your front desk uses.',
            ),
            (
                'Which payment options can guests use when booking online?',
                'Current checkout code supports Stripe, and Indian payment gateways and UPI are supported. Our team confirms your active India gateway setup during the demo.',
            ),
            (
                'Can guests see meal plans like breakfast or half board?',
                'Yes. You configure EP, CP, MAP and AP meal plans in your property setup, and the booking engine calculates the stay total using the selected plan.',
            ),
            (
                'Can we test the booking engine before going live?',
                'Yes. Book a 30-minute demo using the form below and we will walk through the guest booking flow alongside the front desk dashboard.',
            ),
        ],
        'related': ['property-management-system', 'payments-and-reporting', 'revenue-management', 'hotels-and-resorts'],
    },

    'marketplace': {
        'section': 'product',
        'section_label': 'Product',
        'slug': 'marketplace',
        'url_path': '/product/marketplace/',
        'name': 'Marketplace',
        'meta_title': 'Partner API & Integrations Marketplace - Ima-PMS',
        'meta_description': 'Connect approved booking agents, WhatsApp reservation tools and partner systems to Ima-PMS using scoped Partner API keys. View live API features and open connector status.',
        'eyebrow': 'API & partner register',
        'h1': 'Scoped partner API for approved booking tools and extensions.',
        'lead': 'Connect Ima CRM or your own approved reservation tools with isolated API keys locked to specific properties. We list only real, working endpoints today and mark third-party add-ons honestly.',
        'default_property_type': '',
        'image': 'assets/images/pages/operations-desk.jpg',
        'image_alt': 'Clean hotel operations desk setup ready for partner system connections',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Partner API controls',
        'card_pill': 'Live today',
        'card_specs': [
            ('Authentication', 'X-API-Key + hashed X-API-Secret'),
            ('Property isolation', 'Per-hotel / per-chain scoping'),
            ('Key revocation', 'Instant, no server restart'),
            ('External app catalog', '[TO CONFIRM]'),
        ],
        'features_eyebrow': 'Built for controlled access',
        'features_heading': 'How Ima-PMS handles partner connections',
        'features_lead': 'Share only the exact property data an approved tool needs, and revoke it anytime.',
        'features': [
            {
                'title': 'Multi-tenant Partner API keys',
                'what': 'Create separate API keys and hashed secrets for each external company or tool. Scope each key strictly to allowed hotels or chains.',
                'example': 'You give a travel partner read and quote access to your Jaipur hotel only. If their key tries to view another property, the server blocks it with HTTP 403.',
            },
            {
                'title': 'Live endpoints for AI and WhatsApp booking desks',
                'what': 'Seven structured /api/agent/ endpoints cover property info, availability, INR quote, atomic reserve, booking status, payment confirmation and cancel.',
                'example': 'An approved WhatsApp assistant checks Friday availability, sends the guest an INR quote with GST, holds the room pending advance and confirms once paid.',
            },
            {
                'title': 'Server-side discount guardrails',
                'what': 'Discount limits are enforced on the server, not left up to external scripts or chat bots.',
                'example': 'If an automated agent attempts an unauthorized discount above your configured limit, the API rejects the quote with HTTP 400.',
            },
            {
                'title': 'Instant key rotation and shut-off',
                'what': 'Disable a compromised key or rotate its secret directly in admin settings with immediate effect.',
                'example': 'You stop working with an outside agency. You uncheck Is active in Partner API Clients and access ends right away.',
            },
        ],
        'steps_heading': 'How to connect an approved partner tool',
        'steps': [
            ('01', 'List the tool you want to connect', 'Share whether you plan to connect Ima CRM, a custom WhatsApp desk or another partner system.'),
            ('02', 'Create a scoped API client', 'Assign only the required hotels and scopes (read, quote, reserve, confirm payment or cancel).'),
            ('03', 'Test and launch safely', 'Verify quotes, holds and cancellations in Postman or staging before switching to live bookings.'),
        ],
        'scope_rows': [
            ('Partner API Client keys with PBKDF2-hashed secrets', 'Live today in ImaHotel admin.'),
            ('Ima CRM WhatsApp / AI reservation agent endpoints', 'Live today at /api/agent/.'),
            ('Smart locks, accounting ERPs, POS and channel apps', '[TO CONFIRM] Ask during your demo for roadmap status.'),
            ('Public self-serve app store', '[TO CONFIRM] Managed onboarding used today.'),
        ],
        'faqs': [
            (
                'Does Ima-PMS have a live API for WhatsApp or AI reservation agents?',
                'Yes. Ima-PMS provides 7 scoped /api/agent/ endpoints covering property info, availability, INR quotes, atomic reservations, booking lookup, payment confirmation and cancellations.',
            ),
            (
                'Can two different companies share our PMS safely?',
                'Yes. External partner API keys are isolated by allowed hotel chains and allowed hotels. A key assigned to Company A cannot access Company B properties or bookings.',
            ),
            (
                'Which third-party apps are pre-built in the marketplace?',
                'The Ima CRM reservation agent integration is implemented via the Partner API. Other third-party app connectors such as smart locks, accounting ERPs or POS plugins are [TO CONFIRM].',
            ),
            (
                'What happens if a partner API key leaks?',
                'An administrator can deactivate the client or rotate the API secret in Django Admin immediately, with no server restart required.',
            ),
        ],
        'related': ['property-management-system', 'channel-manager', 'payments-and-reporting', 'groups'],
    },

    'revenue-management': {
        'section': 'product',
        'section_label': 'Product',
        'slug': 'revenue-management',
        'url_path': '/product/revenue-management/',
        'name': 'Revenue Management',
        'meta_title': 'Hotel Rate Setup & Revenue Controls - Ima-PMS',
        'meta_description': 'Manage Monday to Sunday weekday and weekend pricing, EP/CP/MAP/AP meal plans, add-on services, GST slabs and server-enforced discount rules inside Ima-PMS.',
        'eyebrow': 'Pricing register',
        'h1': 'Weekday, weekend and meal plan pricing without notepad math.',
        'lead': 'Control room prices clearly by day of week, room category and meal plan so staff quote consistent INR totals every time. Automated AI competitor-based pricing is [TO CONFIRM].',
        'default_property_type': '',
        'image': 'assets/images/pages/hotels-resorts.jpg',
        'image_alt': 'Indian heritage boutique resort courtyard representing seasonal room pricing',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Rate control rules',
        'card_pill': 'Live today',
        'card_specs': [
            ('Day-of-week pricing', 'Monday to Sunday rates'),
            ('Meal plans', 'EP, CP, MAP, AP'),
            ('Discount guardrail', 'Server-enforced limit'),
            ('AI dynamic pricing', '[TO CONFIRM]'),
        ],
        'features_eyebrow': 'Practical pricing tools',
        'features_heading': 'How Ima-PMS helps you protect room revenue',
        'features_lead': 'Start with clean, accurate pricing rules before adding complex automation.',
        'features': [
            {
                'title': 'Separate weekday and weekend rates',
                'what': 'Set distinct prices for every day from Monday to Sunday for each room category inside Rate Setup.',
                'example': 'Your resort charges more on Friday and Saturday than Tuesday. When a guest books Thursday to Sunday, Ima-PMS totals each night at its own day rate automatically.',
            },
            {
                'title': 'Meal plan rate mapping (EP, CP, MAP, AP)',
                'what': 'Attach clear pricing for room-only (EP), breakfast (CP), half board (MAP) and full board (AP) plans.',
                'example': 'A family upgrades from EP to MAP on check-in day. Staff pick MAP and read out the updated total instead of recalculating by hand.',
            },
            {
                'title': 'Paid add-on services and extra mattress charges',
                'what': 'List optional services such as airport pickup or local tours alongside room rates so quotes include every payable item.',
                'example': 'A guest adds airport transfer and an extra mattress for a child. Both appear cleanly inside the reservation quote.',
            },
            {
                'title': 'Server-side discount policy enforcement',
                'what': 'Limit discounts allowed through booking agent API calls using server configuration (default 0% unless approved).',
                'example': 'A caller pushes a chat agent for an unapproved 15% discount. The server blocks it and returns your configured policy message instead.',
            },
        ],
        'steps_heading': 'How to organize your rate sheet',
        'steps': [
            ('01', 'List categories and meal plans', 'Confirm which room types offer EP, CP, MAP or AP pricing.'),
            ('02', 'Enter Monday to Sunday rates', 'Charge weekday and weekend demand accurately across every category.'),
            ('03', 'Pair with GST slabs and policies', 'Match each tariff range to its GST slab and review cancellation penalty rules.'),
        ],
        'scope_rows': [
            ('Mon-Sun weekday/weekend rate setup per category', 'Live today in Rate Setup.'),
            ('EP, CP, MAP and AP meal plan mapping', 'Live today in Meal Plan & Rate Mapping.'),
            ('Server-enforced API discount limit', 'Live today in /api/agent/.'),
            ('Automated AI / competitor-scraping dynamic pricing', '[TO CONFIRM] Not claimed as live until verified.'),
        ],
        'faqs': [
            (
                'Can I charge higher prices on weekends than weekdays?',
                'Yes. Rate Setup supports distinct prices from Monday to Sunday for each room category and meal plan.',
            ),
            (
                'Does Ima-PMS include automated AI competitor rate scraping?',
                'Automated AI dynamic pricing and competitor rate scraping are [TO CONFIRM]. Today, owners control weekday/weekend tariffs, meal plans, add-on services and server-side discount caps directly.',
            ),
            (
                'Which meal plans does Ima-PMS support?',
                'Ima-PMS supports EP (room only), CP (breakfast), MAP (half board) and AP (full board) rate plans.',
            ),
            (
                'How does GST apply to quoted room prices?',
                'Quotes pull the active GST slab you configure in Tax Setup so guests see the tax amount before paying an advance.',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'payments-and-reporting', 'hotels-and-resorts'],
    },

    'payments-and-reporting': {
        'section': 'product',
        'section_label': 'Product',
        'slug': 'payments-and-reporting',
        'url_path': '/product/payments-and-reporting/',
        'name': 'Payments and Reporting',
        'meta_title': 'Hotel Payments, GST Invoices & Excel Reports - Ima-PMS',
        'meta_description': 'Track paid and pending advances, configure GST slabs, download PDF room invoices, email copies to guests and export Excel reports with Ima-PMS.',
        'eyebrow': 'Finance & invoice register',
        'h1': 'Track every payment, GST slab and invoice without retyping.',
        'lead': 'Keep paid advances, pending balances, PDF room invoices and Excel exports tied directly to each booking so your front desk and accountant stay aligned.',
        'default_property_type': '',
        'image': 'assets/images/pages/operations-desk.jpg',
        'image_alt': 'Neatly organized hospitality manager desk with ledger notebook and laptop',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Billing and exports',
        'card_pill': 'Live today',
        'card_specs': [
            ('Online checkout', 'Stripe live; India gateways supported'),
            ('Tax setup', 'Configurable GST slabs'),
            ('Invoices', 'Printable PDF and email send'),
            ('Accounting export', 'Excel download'),
        ],
        'features_eyebrow': 'Front desk to accountant',
        'features_heading': 'What Payments and Reporting handles',
        'features_lead': 'Fewer month-end surprises and cleaner check-out paperwork.',
        'features': [
            {
                'title': 'Confirmed and pending payment tracking',
                'what': 'Review every reservation payment inside Payment Details, clearly separated into confirmed and advance-pending records.',
                'example': 'An agent books a room with 50% advance pending. Your desk sees the pending balance before arrival and updates it to confirmed as soon as payment arrives.',
            },
            {
                'title': 'Online checkout and gateway support',
                'what': 'Collect online booking payments directly through the checkout flow. Current code supports Stripe, and Indian payment gateways and UPI are supported (active India gateway confirmed on demo).',
                'example': 'A guest books online from Mumbai and pays their advance before leaving home, saving reception from chasing manual bank screenshots.',
            },
            {
                'title': 'PDF room invoices and guest email',
                'what': 'Generate clean reservation confirmations and room invoices as PDF files, and email copies directly to the guest.',
                'example': 'A business traveller needs an invoice while checking out for a morning flight. Your desk downloads the PDF and emails it before they reach the lobby door.',
            },
            {
                'title': 'Excel exports for your accountant',
                'what': 'Export booking and invoice records to Excel spreadsheets inside Invoice Details instead of manually copying rows.',
                'example': 'At the end of the month, your accountant downloads one Excel file of stays and tax amounts instead of reading handwritten register pages.',
            },
        ],
        'steps_heading': 'Simple daily billing workflow',
        'steps': [
            ('01', 'Configure GST slabs once', 'Set active tax percentages in Tax Setup matching your room tariff structure.'),
            ('02', 'Record advances and balances', 'Track pending holds and confirmed payments directly inside Payment Details.'),
            ('03', 'Issue PDFs and export monthly', 'Email PDF invoices at check-out and download Excel records for filing and review.'),
        ],
        'scope_rows': [
            ('Payment Details (confirmed & pending status)', 'Live today.'),
            ('Stripe checkout code', 'Live today.'),
            ('Indian payment gateways and UPI', 'Supported; active India gateway confirmed on demo.'),
            ('PDF room invoice, email send and Excel export', 'Live today in Invoices Details.'),
            ('GST e-invoicing (IRN) and automated night audit emails', '[TO CONFIRM] Ask during your demo.'),
        ],
        'faqs': [
            (
                'Can Ima-PMS download PDF invoices and export Excel reports?',
                'Yes. From Invoices Details your team can generate reservation confirmations, download room invoices as PDF files, email invoices to guests and export data to Excel.',
            ),
            (
                'Are Indian payment gateways and UPI supported?',
                'Current checkout code supports Stripe, and Indian payment gateways and UPI are supported. Confirm your active India gateway setup during the demo.',
            ),
            (
                'Can I track 50% advance bookings before full payment arrives?',
                'Yes. Ima-PMS tracks advance-pending holds separately from confirmed payments so staff always know which guests still owe a balance at check-in.',
            ),
            (
                'Does Ima-PMS support GST e-invoicing (IRN) automatically?',
                'GST tax slabs and GST room invoices are live today. Direct government GST e-invoicing (IRN) integration is [TO CONFIRM].',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'revenue-management', 'groups'],
    },

    # =========================================================================
    # SOLUTION PAGES (5)
    # =========================================================================
    'hotels-and-resorts': {
        'section': 'solution',
        'section_label': 'Solution',
        'slug': 'hotels-and-resorts',
        'url_path': '/solutions/hotels-and-resorts/',
        'name': 'Hotels & Resorts',
        'meta_title': 'PMS for Independent Hotels & Resorts in India - Ima-PMS',
        'meta_description': 'Manage rooms, floors, meal plans (EP, CP, MAP, AP), weekend pricing, add-on services, GST invoices and direct bookings for independent hotels and resorts in India.',
        'eyebrow': 'Property solution',
        'h1': 'Cloud PMS built for independent hotels and resorts in India.',
        'lead': 'Handle walk-ins, corporate stays, weekend resort packages, add-on services and GST invoices from one browser screen across every shift.',
        'default_property_type': 'Independent hotel',
        'image': 'assets/images/pages/hotels-resorts.jpg',
        'image_alt': 'Warm sunlit courtyard of an independent heritage hotel and resort in India',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Hotel & resort setup',
        'card_pill': 'Live today',
        'card_specs': [
            ('Property fit', 'Independent hotels and resorts'),
            ('Meal plans', 'EP, CP, MAP, AP'),
            ('Properties live today', '5'),
            ('Onboarding time', '24 to 48 hours'),
        ],
        'features_eyebrow': 'Built for full-service stays',
        'features_heading': 'How hotels and resorts use Ima-PMS daily',
        'features_lead': 'Clear screens for receptionists, reservations agents, managers and accounts.',
        'features': [
            {
                'title': 'Floor and room-category organization',
                'what': 'Map room categories and exact room numbers by floor so reception can honour guest preferences accurately.',
                'example': 'An elderly couple requests a ground-floor Deluxe room. Staff check Floor 1 availability and lock Room 102 immediately.',
            },
            {
                'title': 'Resort add-on services and meal plans',
                'what': 'Sell airport pickup, extra mattresses or local activities alongside EP, CP, MAP and AP stay plans.',
                'example': 'A family books three weekend nights with MAP meals and airport transfer. Reservations shares one exact INR quote with GST before taking the advance.',
            },
            {
                'title': 'Shift-proof guest notes',
                'what': 'Keep arrival times, child ages and special requests attached to the guest profile so nothing is lost during shift handover.',
                'example': 'Night staff log a late check-out request and extra breakfast count; morning staff see it right away on the booking.',
            },
            {
                'title': 'Corporate GST invoices and Excel exports',
                'what': 'Issue PDF room invoices at check-out and send clean monthly Excel files to your accountant.',
                'example': 'A corporate guest leaves early for the airport. Reception emails the PDF GST invoice before the cab arrives.',
            },
        ],
        'steps_heading': 'Go live in three short steps',
        'steps': [
            ('01', 'Book a 30-minute walkthrough', 'Share your room count and city. We respond within 6 hours to schedule a live demo.'),
            ('02', 'Import room list and tariffs', 'Add room categories, floors, weekday/weekend rates, meal plans and GST slabs.'),
            ('03', 'Switch on staff logins', 'Onboarding finishes in 24 to 48 hours depending on data availability from your side.'),
        ],
        'scope_rows': [
            ('Room assignment, guest profiles and shift handover notes', 'Live today.'),
            ('Mon-Sun rates, EP/CP/MAP/AP plans and add-ons', 'Live today.'),
            ('Direct booking engine and PDF/Excel invoices', 'Live today.'),
            ('OTA channel manager sync', '[TO CONFIRM] Ask on demo for your active OTAs.'),
            ('Restaurant POS and housekeeping mobile app', '[TO CONFIRM] Ask on demo.'),
        ],
        'faqs': [
            (
                'Can Ima-PMS handle resort packages with meals and airport transfers?',
                'Yes. You can configure EP, CP, MAP and AP meal plans plus paid add-on services such as airport pickup so quotes show one clear INR total with GST.',
            ),
            (
                'Can our front desk assign specific floors or room numbers?',
                'Yes. Each room category maps to real room numbers and floors, allowing staff to pick lower floors or preferred rooms when guests ask.',
            ),
            (
                'How long does it take to set up a 20-room hotel or resort?',
                'Onboarding takes 24 to 48 hours depending on data availability from the customer side.',
            ),
            (
                'What support hours are included for hotel reception teams?',
                'Support hours are 24 hours. Phone lines are 011 4558 6499, +91-9871-192-979 and +91-9717-043-263.',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'revenue-management', 'groups'],
    },

    'hostels': {
        'section': 'solution',
        'section_label': 'Solution',
        'slug': 'hostels',
        'url_path': '/solutions/hostels/',
        'name': 'Hostels',
        'meta_title': 'Hostel Management Software for India - Bed & Dorm Rules - Ima-PMS',
        'meta_description': 'Run private rooms and dorms with dedicated bed-level dorm sharing rules, weekend rates, guest profiles, advance tracking and PDF invoices using Ima-PMS.',
        'eyebrow': 'Property solution',
        'h1': 'Hostel management software for private rooms and shared dorms.',
        'lead': 'Track open units and dorm beds clearly, handle weekend price jumps, store guest contact details and collect advance payments without spreadsheet chaos.',
        'default_property_type': 'Hostel',
        'image': 'assets/images/pages/hostels-dorm.jpg',
        'image_alt': 'Clean modern backpacker hostel dorm room in India with wooden bunk beds and warm lighting',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Hostel setup',
        'card_pill': 'Live today',
        'card_specs': [
            ('Dorm bed sharing rules', 'Dedicated rules supported'),
            ('Private + dorm mix', 'Managed under one login'),
            ('Weekend pricing', 'Mon-Sun rate setup'),
            ('Onboarding time', '24 to 48 hours'),
        ],
        'features_eyebrow': 'Built for busy hostel desks',
        'features_heading': 'How hostels use Ima-PMS every day',
        'features_lead': 'Fast check-ins, clear open counts on sold-out weekends and simple payment tracking.',
        'features': [
            {
                'title': 'Dedicated bed-level dorm sharing rules',
                'what': 'Dedicated bed-level dorm sharing rules are supported alongside private rooms so backpacker hostels track spots accurately without double-assigning.',
                'example': 'Two friends walk in late on a Friday evening. Reception checks which dorm beds are open across Friday and Saturday, checks the weekend rate and holds both spots cleanly.',
            },
            {
                'title': 'Weekend and peak-day pricing',
                'what': 'Set distinct Monday to Sunday rates for dorms and private rooms inside Rate Setup.',
                'example': 'Your Rishikesh or Goa hostel charges a higher rate on Saturday nights than Tuesdays. Staff select the dates and read out the exact total without guessing.',
            },
            {
                'title': 'Guest profiles and arrival notes',
                'what': 'Keep guest phone numbers, emails and check-in preferences stored on the booking.',
                'example': 'A solo traveller emails about arriving at 6 am by overnight bus. Morning reception sees the arrival note right on the booking profile.',
            },
            {
                'title': 'Pending advance tracking and direct bookings',
                'what': 'Track paid and advance-pending bookings inside Payment Details and let travellers check open spots directly on your web page.',
                'example': 'A group books three spots online and pays a partial advance. Your desk sees the exact pending balance before issuing keys.',
            },
        ],
        'steps_heading': 'Start running your hostel on Ima-PMS',
        'steps': [
            ('01', 'Book a 30-minute demo', 'Mention your mix of dorm beds and private rooms so we tailor the walkthrough.'),
            ('02', 'Set up categories and bed rules', 'Load dorms, private rooms, weekday/weekend rates and GST slabs.'),
            ('03', 'Train reception and open bookings', 'Onboarding takes 24 to 48 hours depending on data availability from your side.'),
        ],
        'scope_rows': [
            ('Dedicated bed-level dorm sharing rules', 'Confirmed / supported.'),
            ('Private rooms and dorm categories together', 'Live today.'),
            ('Direct booking engine, payments and PDF invoices', 'Live today.'),
            ('OTA hostel sync (Hostelworld, Booking.com, MakeMyTrip)', '[TO CONFIRM] Ask on demo.'),
            ('Digital ID scan / C-Form automation', '[TO CONFIRM] Ask on demo.'),
        ],
        'faqs': [
            (
                'Does Ima-PMS support dedicated bed-level dorm sharing rules for hostels?',
                'Yes. Dedicated bed-level dorm sharing rules are supported alongside private rooms inside Ima-PMS. We walk through your exact dorm layout during the demo.',
            ),
            (
                'Can I manage both dorm beds and private rooms in one account?',
                'Yes. You create separate accommodation categories for dorms and private rooms, each with its own Monday to Sunday pricing and GST slab.',
            ),
            (
                'Can hostels take direct bookings from their own website?',
                'Yes. The included booking engine lets travellers check open dates online and reserve directly. Online checkout supports Stripe, and Indian payment gateways and UPI are supported.',
            ),
            (
                'How fast can a hostel go live?',
                'Onboarding takes 24 to 48 hours depending on data availability from the customer side. Response time to demo requests is within 6 hours.',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'payments-and-reporting', 'bnbs-and-inns'],
    },

    'bnbs-and-inns': {
        'section': 'solution',
        'section_label': 'Solution',
        'slug': 'bnbs-and-inns',
        'url_path': '/solutions/bnbs-and-inns/',
        'name': 'B&Bs and Inns',
        'meta_title': 'PMS Software for B&Bs and Inns in India - Ima-PMS',
        'meta_description': 'Run your bed and breakfast or small inn from any phone or laptop browser. Manage direct bookings, breakfast meal plans, guest notes and GST invoices with Ima-PMS.',
        'eyebrow': 'Property solution',
        'h1': 'Simple cloud PMS for B&Bs, guesthouses and small inns.',
        'lead': 'Built for owners who handle bookings themselves. Check open rooms from your phone browser, manage breakfast plans, record payments and send clean PDF invoices without bulky software.',
        'default_property_type': 'B&B',
        'image': 'assets/images/pages/bnb-verandah.jpg',
        'image_alt': 'Cozy Indian bed and breakfast verandah prepared for morning tea and breakfast',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'B&B and inn setup',
        'card_pill': 'Live today',
        'card_specs': [
            ('Access', 'Phone or laptop browser'),
            ('Breakfast plans', 'EP, CP, MAP, AP rates'),
            ('Invoices', 'PDF download and email'),
            ('Support hours', '24 hours'),
        ],
        'features_eyebrow': 'Built for hands-on hosts',
        'features_heading': 'How B&B and inn owners save desk time',
        'features_lead': 'Everything stays in one calm register instead of five WhatsApp groups and paper diaries.',
        'features': [
            {
                'title': 'Check availability from anywhere in a browser',
                'what': 'Log in on your phone, tablet or laptop without installing desktop software or buying an office PC.',
                'example': 'You are picking up breakfast supplies when a repeat guest calls for next Sunday. You open Ima-PMS on your phone, confirm Room 2 is free and enter the booking immediately.',
            },
            {
                'title': 'Breakfast and stay preferences clearly logged',
                'what': 'Offer room-only (EP) or breakfast-included (CP) pricing and keep dietary or extra mattress notes right on the guest profile.',
                'example': 'Before making morning tea, you glance at the booking notes and know Room 1 wants early breakfast while Room 3 asked for an extra mattress.',
            },
            {
                'title': 'Direct booking link for repeat guests',
                'what': 'Let guests view open rooms and submit booking requests online instead of playing phone tag.',
                'example': 'A past guest sends your booking page to a friend visiting town. The friend books open dates online and lands neatly in your dashboard.',
            },
            {
                'title': 'Clean GST invoices without word-doc templates',
                'what': 'Apply your configured GST slab, download a PDF room invoice and email it to the guest at check-out.',
                'example': 'A guest staying for work asks for a proper invoice. You send the PDF from Invoices Details in seconds.',
            },
        ],
        'steps_heading': 'Easy start for small properties',
        'steps': [
            ('01', 'Share your room count on the demo form', 'We schedule a 30-minute walkthrough within 6 hours.'),
            ('02', 'Add rooms, breakfast rates and taxes', 'Enter your rooms, EP/CP prices and GST slab inside one simple menu.'),
            ('03', 'Start recording stays', 'Onboarding takes 24 to 48 hours depending on data availability from your side.'),
        ],
        'scope_rows': [
            ('Browser-based access on phone or laptop', 'Live today.'),
            ('Direct booking engine and guest profiles', 'Live today.'),
            ('PDF room invoices, email send and Excel export', 'Live today.'),
            ('Monthly pricing and free trial', 'Quoted by room count during demo. Free trial: [TO CONFIRM].'),
            ('OTA sync (Airbnb, Booking.com, MakeMyTrip)', '[TO CONFIRM] Ask on demo.'),
        ],
        'faqs': [
            (
                'Do I need a front desk computer to run Ima-PMS at my B&B?',
                'No. Ima-PMS runs in a web browser, so you can check rooms, enter bookings and view payment status from a phone, tablet or laptop.',
            ),
            (
                'Can I offer both room-only and breakfast-included rates?',
                'Yes. Configure EP (room only) and CP (breakfast included) rates per room category, including different prices for weekdays and weekends.',
            ),
            (
                'Can I quote GST and email PDF invoices to guests?',
                'Yes. You configure your GST slab in Tax Setup, and Invoices Details lets you download and email PDF room invoices directly.',
            ),
            (
                'How much does Ima-PMS cost for a small inn or B&B?',
                'Pricing is quoted based on property type and room count during the demo. Book a 30-minute walkthrough to get a clear number.',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'vacation-rentals', 'hostels'],
    },

    'vacation-rentals': {
        'section': 'solution',
        'section_label': 'Solution',
        'slug': 'vacation-rentals',
        'url_path': '/solutions/vacation-rentals/',
        'name': 'Vacation Rentals',
        'meta_title': 'Vacation Rental & Villa Management Software India - Ima-PMS',
        'meta_description': 'Manage holiday homes, villas and serviced stays in India with weekend pricing, direct bookings, advance payment tracking, add-on services and PDF invoices.',
        'eyebrow': 'Property solution',
        'h1': 'Cloud PMS for holiday villas, homestays and vacation rentals.',
        'lead': 'Keep villa availability, Friday to Sunday rates, extra-bed or transfer add-ons, advance payments and guest invoices tidy across one or more rental units.',
        'default_property_type': 'Resort',
        'image': 'assets/images/pages/vacation-rental.jpg',
        'image_alt': 'Serene Indian holiday villa living room opening onto a shaded sunlit garden patio',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Villa & rental setup',
        'card_pill': 'Live today',
        'card_specs': [
            ('Multi-unit control', 'Property chain login supported'),
            ('Pricing', 'Weekday & weekend rates'),
            ('Add-ons', 'Transfers & extra mattress'),
            ('Onboarding time', '24 to 48 hours'),
        ],
        'features_eyebrow': 'Built for villas and holiday stays',
        'features_heading': 'How vacation rental owners use Ima-PMS',
        'features_lead': 'Manage multiple villas cleanly from one screen without double-booking peak weekends.',
        'features': [
            {
                'title': 'Manage several villas under one chain login',
                'what': 'Add multiple homes or villas inside Property Chain so you switch between calendars without separate accounts.',
                'example': 'You manage three villas in Alibaug or Goa. From one browser login you check which villa is open for the long weekend.',
            },
            {
                'title': 'Higher weekend and holiday-day tariffs',
                'what': 'Set distinct Monday to Sunday pricing so Friday and Saturday stays reflect real weekend demand.',
                'example': 'A group books Thursday to Sunday. Ima-PMS prices Thursday at the weekday rate and Friday-Saturday at the weekend rate automatically.',
            },
            {
                'title': 'Advance holds and fast cancellation release',
                'what': 'Track 50% advance-pending holds cleanly and release dates immediately if a group cancels.',
                'example': 'A family cancels a villa stay before paying the balance. The unit opens right back up for new direct requests.',
            },
            {
                'title': 'Direct booking page and PDF receipts',
                'what': 'Share a direct booking page for repeat guests, collect checkout payments and email PDF invoices.',
                'example': 'A guest who found you last winter books directly again and receives a clear PDF confirmation with GST breakdown.',
            },
        ],
        'steps_heading': 'Set up your villas in three steps',
        'steps': [
            ('01', 'List your villas or rental units', 'Tell us how many units you manage during the demo request.'),
            ('02', 'Configure weekend rates and add-ons', 'Enter Mon-Sun tariffs, extra mattress charges and house rules.'),
            ('03', 'Share direct booking links', 'Onboarding finishes in 24 to 48 hours depending on data availability from your side.'),
        ],
        'scope_rows': [
            ('Multi-property / villa chain under one login', 'Live today in Property Chain.'),
            ('Mon-Sun pricing, add-ons and GST slabs', 'Live today.'),
            ('Direct booking engine and PDF/Excel invoices', 'Live today.'),
            ('Airbnb / Vrbo / MakeMyTrip iCal or API sync', '[TO CONFIRM] Ask on demo.'),
            ('Security deposit auto-refunds', '[TO CONFIRM] Ask on demo.'),
        ],
        'faqs': [
            (
                'Can I manage more than one villa or holiday home in one account?',
                'Yes. Property Chain lets you add multiple properties under a single owner login and assign staff to the units they handle.',
            ),
            (
                'Does Ima-PMS sync automatically with Airbnb or Vrbo?',
                'Live third-party OTA channel manager connections including Airbnb and Vrbo are [TO CONFIRM]. Confirm current options on your 30-minute demo.',
            ),
            (
                'Can I charge separate rates for weekdays and weekends?',
                'Yes. You can configure individual Monday to Sunday rates for each unit category and meal plan.',
            ),
            (
                'Can guests book a villa directly and receive a GST invoice?',
                'Yes. Direct bookings capture guest details and online payments (Stripe live; Indian gateways and UPI supported), and Invoices Details creates downloadable PDF invoices.',
            ),
        ],
        'related': ['property-management-system', 'booking-engine', 'bnbs-and-inns', 'groups'],
    },

    'groups': {
        'section': 'solution',
        'section_label': 'Solution',
        'slug': 'groups',
        'url_path': '/solutions/groups/',
        'name': 'Groups',
        'meta_title': 'Multi-Property Hotel Group PMS Software India - Ima-PMS',
        'meta_description': 'Run a group of hotels, resorts, hostels or villas under one Property Chain login. Assign staff per chain, isolate API keys and export PDF/Excel reports with Ima-PMS.',
        'eyebrow': 'Multi-property solution',
        'h1': 'One login to run your group of hotels, hostels or resorts.',
        'lead': 'Manage multiple properties under one Property Chain, assign staff to the right chain, keep tax slabs accurate per property and pull PDF and Excel records cleanly.',
        'default_property_type': 'Independent hotel',
        'image': 'assets/images/pages/operations-desk.jpg',
        'image_alt': 'Central hospitality group management desk overlooking bookings and reports',
        'image_credit': IMAGE_CREDIT,
        'card_title': 'Property chain control',
        'card_pill': 'Live today',
        'card_specs': [
            ('Multi-property login', 'Property Chain dashboard'),
            ('Staff scoping', 'Assigned chain users only'),
            ('Partner API isolation', 'Per-chain / per-hotel keys'),
            ('Support hours', '24 hours'),
        ],
        'features_eyebrow': 'Built for growing owners',
        'features_heading': 'How property groups operate inside Ima-PMS',
        'features_lead': 'Keep every property structured the same way while limiting access to the right team members.',
        'features': [
            {
                'title': 'Property Chain structure under one owner login',
                'what': 'Group all hotels, resorts, hostels or villas inside a single Property Chain and view property-level rooms, rates, taxes and bookings from one dashboard.',
                'example': 'An owner operates a resort in Jim Corbett and a boutique hotel in Delhi. One login lets them inspect bookings and invoices for both.',
            },
            {
                'title': 'Staff users scoped to their assigned chain',
                'what': 'Attach staff accounts to specific hotel chains so teams see only the properties they operate, not unrelated companies.',
                'example': 'You hire a new manager for Group A. They manage rooms, rates and bookings inside Group A while remaining blocked from Group B data.',
            },
            {
                'title': 'Per-property rates, GST slabs and policies',
                'what': 'Each property keeps its own room categories, Monday to Sunday tariffs, meal plans, GST slabs and add-on services.',
                'example': 'Your city business hotel uses one weekday tariff and meal plan mix while your weekend resort uses a different one, both cleanly separated.',
            },
            {
                'title': 'Isolated Partner API keys for external desks',
                'what': 'Issue API credentials restricted to allowed chains or specific hotels, and revoke any key instantly.',
                'example': 'A central reservation partner receives access to two of your properties only. Calls to any third property return HTTP 403.',
            },
        ],
        'steps_heading': 'Roll out across your properties',
        'steps': [
            ('01', 'Map your chain and staff roles', 'List each property, owner login and staff accounts during the 30-minute demo.'),
            ('02', 'Configure each property cleanly', 'Load room lists, rate plans, meal plans and GST slabs per property.'),
            ('03', 'Go live and review exports', 'Standard onboarding takes 24 to 48 hours per property depending on data availability from your side.'),
        ],
        'scope_rows': [
            ('Property Chain multi-property login and staff assignment', 'Live today.'),
            ('Per-property rooms, rates, GST slabs and invoices', 'Live today.'),
            ('Multi-tenant Partner API isolation', 'Live today in ImaHotel admin.'),
            ('Group volume pricing', 'Quoted based on property count and rooms during the demo.'),
            ('Cross-property consolidated BI dashboard', '[TO CONFIRM] Ask on demo.'),
        ],
        'faqs': [
            (
                'Can one owner manage multiple hotels or resorts from one login?',
                'Yes. Property Chain lets an owner add multiple properties under one account and switch between rooms, rates, taxes, bookings, payments and invoices.',
            ),
            (
                'Can we restrict staff so they only see their own property chain?',
                'Yes. Administrators assign staff users directly to their hotel chain so they cannot access unrelated chains or companies.',
            ),
            (
                'Can each property inside a group have different rates and GST slabs?',
                'Yes. Room types, Monday to Sunday rates, meal plans, add-on services and GST slabs are configured per property.',
            ),
            (
                'How is multi-property pricing calculated?',
                'Pricing is quoted based on property types and total room count during your 30-minute demo. We respond to requests within 6 hours.',
            ),
        ],
        'related': ['property-management-system', 'marketplace', 'payments-and-reporting', 'hotels-and-resorts'],
    },
}


def get_related_pages(slugs):
    return [PAGES[s] for s in slugs if s in PAGES]
