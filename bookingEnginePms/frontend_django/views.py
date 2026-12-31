# -*- encoding: utf-8 -*-
"""
Views for the public Ima-PMS landing page, Product/Solution SEO pages,
demo booking form, and crawler discovery files (sitemap.xml, robots.txt, llms.txt).
"""
import json
import logging
import re

from django.conf import settings
from django.core.mail import send_mail
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.templatetags.static import static
from django.views.decorators.http import require_GET, require_POST

from .pages_data import (
    PAGES,
    PRODUCT_NAV,
    SITE_ORIGIN,
    SOLUTION_NAV,
    get_related_pages,
)

logger = logging.getLogger(__name__)

ALLOWED_PROPERTY_TYPES = {
    'Independent hotel',
    'Hostel',
    'B&B',
    'Resort',
}

DEMO_INBOX = 'info@ima-appweb.com'
PHONE_RE = re.compile(r'^[0-9+\-\s()]{7,20}$')
EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')
LASTMOD_DATE = '2026-12-31'


def _wants_json(request):
    return request.headers.get('X-Requested-With') == 'XMLHttpRequest' or (
        'application/json' in request.headers.get('Accept', '')
    )


def _clean(value, max_len=200):
    return (value or '').strip()[:max_len]


def _build_page_schema(page, canonical_url):
    provider = {
        '@type': 'Organization',
        'name': 'ImaAppweb',
        'url': f'{SITE_ORIGIN}/',
        'email': 'info@ima-appweb.com',
        'telephone': '+91-9871-192-979',
        'address': {
            '@type': 'PostalAddress',
            'streetAddress': '2nd Floor, G-36, Opposite Main Market, Green Park',
            'addressLocality': 'New Delhi',
            'postalCode': '110016',
            'addressCountry': 'IN',
        },
    }

    graph = [
        {
            '@type': 'SoftwareApplication',
            'name': f"Ima-PMS {page['name']}",
            'applicationCategory': 'BusinessApplication',
            'applicationSubCategory': 'Hotel Property Management System',
            'operatingSystem': 'Web browser',
            'url': canonical_url,
            'description': page['meta_description'],
            'areaServed': {'@type': 'Country', 'name': 'India'},
            'provider': provider,
        },
        {
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE_ORIGIN}/'},
                {'@type': 'ListItem', 'position': 2, 'name': page['name'], 'item': canonical_url},
            ],
        },
        {
            '@type': 'FAQPage',
            'mainEntity': [
                {
                    '@type': 'Question',
                    'name': q,
                    'acceptedAnswer': {'@type': 'Answer', 'text': a},
                }
                for q, a in page['faqs']
            ],
        },
    ]

    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)


def Index(request):
    return render(
        request,
        'home.html',
        {'product_nav': PRODUCT_NAV, 'solution_nav': SOLUTION_NAV},
    )


def _render_content_page(request, section, slug):
    page = PAGES.get(slug)
    if not page or page['section'] != section:
        raise Http404('Page not found')

    canonical_url = f"{SITE_ORIGIN}{page['url_path']}"
    og_image_url = f"{SITE_ORIGIN}{static(page['image'])}"
    schema_json = _build_page_schema(page, canonical_url)

    return render(
        request,
        'page_detail.html',
        {
            'page': page,
            'canonical_url': canonical_url,
            'og_image_url': og_image_url,
            'schema_json': schema_json,
            'related_pages': get_related_pages(page['related']),
            'product_nav': PRODUCT_NAV,
            'solution_nav': SOLUTION_NAV,
        },
    )


def product_page(request, slug):
    return _render_content_page(request, 'product', slug)


def solution_page(request, slug):
    return _render_content_page(request, 'solution', slug)


@require_GET
def sitemap_xml(request):
    urls = [('/', '1.0', 'weekly')]
    for item in PRODUCT_NAV:
        urls.append((item['url'], '0.9', 'monthly'))
    for item in SOLUTION_NAV:
        urls.append((item['url'], '0.9', 'monthly'))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, priority, changefreq in urls:
        lines.extend([
            '  <url>',
            f'    <loc>{SITE_ORIGIN}{path}</loc>',
            f'    <lastmod>{LASTMOD_DATE}</lastmod>',
            f'    <changefreq>{changefreq}</changefreq>',
            f'    <priority>{priority}</priority>',
            '  </url>',
        ])
    lines.append('</urlset>')
    return HttpResponse('\n'.join(lines) + '\n', content_type='application/xml; charset=utf-8')


@require_GET
def robots_txt(request):
    content = (
        'User-agent: *\n'
        'Allow: /\n'
        'Allow: /product/\n'
        'Allow: /solutions/\n'
        'Allow: /llms.txt\n'
        'Disallow: /admin/\n'
        'Disallow: /dashboard/\n'
        'Disallow: /authentication/\n'
        'Disallow: /api/\n'
        'Disallow: /request-demo/\n'
        f'Sitemap: {SITE_ORIGIN}/sitemap.xml\n'
    )
    return HttpResponse(content, content_type='text/plain; charset=utf-8')


@require_GET
def llms_txt(request):
    lines = [
        '# Ima-PMS',
        '',
        '> Cloud-based property management system (PMS) for independent hotels, hostels, B&Bs and resorts in India, operated by ImaAppweb (New Delhi).',
        '',
        '## Key facts (verified)',
        f'- Website: {SITE_ORIGIN}/',
        '- Properties live today: 5',
        '- Demo duration: 30 minutes (slots available after enquiry form is submitted)',
        '- Demo response time: within 6 hours',
        '- Onboarding time: 24 to 48 hours depending on data availability from the customer side',
        '- Support hours: 24 hours',
        '- Pricing: Quoted based on property type and room count during the demo',
        '- Online checkout: Stripe live in code; Indian payment gateways and UPI supported (active India gateway confirmed on demo)',
        '- Hostel dorm sharing: Dedicated bed-level dorm sharing rules supported',
        '- Multi-property groups: Supported via Property Chain login and scoped staff access',
        '- Partner API: Scoped Partner API keys with /api/agent/ endpoints (Ima CRM WhatsApp/AI agent flow)',
        '- Invoices and exports: GST tax slabs, printable PDF room invoices, guest email send and Excel export',
        '- Open items marked [TO CONFIRM]: Live OTA channel manager integrations (MakeMyTrip, Goibibo, Booking.com, Agoda, Airbnb), free trial options, GST e-invoicing (IRN), C-Form, ID scan, restaurant POS and housekeeping app',
        '',
        '## Contact',
        '- Phone: 011 4558 6499, +91-9871-192-979, +91-9717-043-263',
        '- Email: info@ima-appweb.com',
        '- Address: 2nd Floor, G-36, Opposite Main Market, Green Park, New Delhi - 110016, India',
        '- Privacy policy: https://www.ima-appweb.com/privacy-policy-ima-appweb/',
        '- Terms of service: https://www.ima-appweb.com/terms-and-condition/',
        '- Parent company hospitality page: https://www.ima-appweb.com/industries/hospitality-and-resorts/',
        '',
        '## Product pages',
    ]
    for item in PRODUCT_NAV:
        p = PAGES[item['slug']]
        lines.append(f"- [{item['label']}]({SITE_ORIGIN}{item['url']}): {p['meta_description']}")

    lines.extend(['', '## Solution pages'])
    for item in SOLUTION_NAV:
        p = PAGES[item['slug']]
        lines.append(f"- [{item['label']}]({SITE_ORIGIN}{item['url']}): {p['meta_description']}")

    lines.extend([
        '',
        '## Discovery',
        f'- Sitemap: {SITE_ORIGIN}/sitemap.xml',
        f'- Robots: {SITE_ORIGIN}/robots.txt',
    ])
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def lllms_redirect(request):
    return redirect('/llms.txt', permanent=True)


@require_POST
def request_demo(request):
    # Honeypot field: silently accept spam submissions without sending mail.
    if _clean(request.POST.get('website'), 120):
        payload = {
            'ok': True,
            'message': 'Thanks. Your demo request has been recorded.',
        }
        return JsonResponse(payload) if _wants_json(request) else render(
            request,
            'home.html',
            {
                'demo_success': payload['message'],
                'product_nav': PRODUCT_NAV,
                'solution_nav': SOLUTION_NAV,
            },
        )

    name = _clean(request.POST.get('name'), 120)
    property_name = _clean(request.POST.get('property_name'), 160)
    property_type = _clean(request.POST.get('property_type'), 40)
    rooms = _clean(request.POST.get('rooms'), 40)
    city = _clean(request.POST.get('city'), 100)
    phone = _clean(request.POST.get('phone'), 40)
    email = _clean(request.POST.get('email'), 160)
    notes = _clean(request.POST.get('notes'), 800)

    errors = {}
    if len(name) < 2:
        errors['name'] = 'Enter your name.'
    if len(property_name) < 2:
        errors['property_name'] = 'Enter your property name.'
    if property_type not in ALLOWED_PROPERTY_TYPES:
        errors['property_type'] = 'Choose a property type.'
    if len(city) < 2:
        errors['city'] = 'Enter your city.'
    if not PHONE_RE.match(phone):
        errors['phone'] = 'Enter a valid phone or WhatsApp number.'
    if email and not EMAIL_RE.match(email):
        errors['email'] = 'Enter a valid email address or leave it blank.'

    if errors:
        payload = {
            'ok': False,
            'message': 'Please check the highlighted fields and try again.',
            'errors': errors,
        }
        if _wants_json(request):
            return JsonResponse(payload, status=400)
        return render(
            request,
            'home.html',
            {
                'demo_error': payload['message'],
                'demo_errors': errors,
                'product_nav': PRODUCT_NAV,
                'solution_nav': SOLUTION_NAV,
                'demo_values': {
                    'name': name,
                    'property_name': property_name,
                    'property_type': property_type,
                    'rooms': rooms,
                    'city': city,
                    'phone': phone,
                    'email': email,
                    'notes': notes,
                },
            },
            status=400,
        )

    subject = f'Ima-PMS demo request: {property_name} ({property_type}, {city})'
    body = (
        f'New demo request from securehotelapp.com\n\n'
        f'Name: {name}\n'
        f'Property: {property_name}\n'
        f'Type: {property_type}\n'
        f'Rooms / beds: {rooms or "Not shared"}\n'
        f'City: {city}\n'
        f'Phone / WhatsApp: {phone}\n'
        f'Email: {email or "Not shared"}\n'
        f'Notes: {notes or "None"}\n'
    )

    email_sent = False
    if getattr(settings, 'EMAIL_HOST_USER', '') and getattr(settings, 'EMAIL_HOST_PASSWORD', ''):
        try:
            send_mail(
                subject=subject,
                message=body,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[DEMO_INBOX],
                fail_silently=False,
            )
            email_sent = True
        except Exception:
            logger.exception('Failed to send Ima-PMS demo request email for %s', property_name)

    if not email_sent:
        logger.info(
            'Demo request received (SMTP not configured or failed): name=%s property=%s type=%s rooms=%s city=%s phone=%s email=%s',
            name,
            property_name,
            property_type,
            rooms,
            city,
            phone,
            email,
        )

    message = (
        'Request received. We will contact you on your phone or WhatsApp '
        'within 6 hours to confirm a demo time.'
    )
    payload = {'ok': True, 'message': message}
    if _wants_json(request):
        return JsonResponse(payload)
    return render(
        request,
        'home.html',
        {
            'demo_success': message,
            'product_nav': PRODUCT_NAV,
            'solution_nav': SOLUTION_NAV,
        },
    )
