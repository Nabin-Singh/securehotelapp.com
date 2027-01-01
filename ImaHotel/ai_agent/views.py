"""
REST API views for the Ima CRM WhatsApp / Voice AI Reservation Agent.

Endpoints:
  GET  /api/agent/property/
  GET  /api/agent/availability/
  POST /api/agent/quote/
  POST /api/agent/reserve/
  GET  /api/agent/bookings/<booking_id>/
  POST /api/agent/bookings/<booking_id>/confirm-payment/
  POST /api/agent/bookings/<booking_id>/cancel/
"""
import datetime
import re
import uuid

from django.conf import settings
from django.db import transaction
from rest_framework import status
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response

from bookings.models import Booking
from guests.models import Guest
from hotel.models import Hotel, HotelServices, PropertyDetail
from mealplan.models import MealPlan
from payments.models import OrderDetail
from rate_mapping.models import RateMapping
from rooms.models import RoomType
from tax_setup.models import Taxes_Setup

from .auth import PartnerKeyOrJWT, SafeJWTAuthentication, ensure_hotel_allowed
from .services import (
    calculate_quote,
    get_cancellation_penalty,
    get_property_policies,
    normalize_meal_plan,
    parse_child_ages,
    parse_date,
    pick_available_rooms,
    serialize_room_type_summary,
)


def _ok(message, data, code=status.HTTP_200_OK):
    return Response({
        'success': True,
        'status_code': code,
        'message': message,
        'data': data,
        'error': '',
    }, status=code)


def _err(message, error='', code=status.HTTP_400_BAD_REQUEST):
    return Response({
        'success': False,
        'status_code': code,
        'message': message,
        'data': {},
        'error': str(error),
    }, status=code)


def _get_hotel(hotel_id):
    return Hotel.objects.select_related('hotel_chain').prefetch_related('hotel_amenities').filter(id=int(hotel_id)).first()


@api_view(['GET'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def property_info(request):
    """Return full property profile, amenities, add-on services, taxes, meal plans & policies."""
    try:
        hotel_id = int(request.GET.get('hotel_id', 1))
    except (TypeError, ValueError):
        return _err('Invalid hotel_id')

    ensure_hotel_allowed(request, hotel_id, scope='read')
    hotel = _get_hotel(hotel_id)
    if not hotel:
        return _err('Hotel not found', code=status.HTTP_404_NOT_FOUND)

    detail = PropertyDetail.objects.filter(hotel_id=hotel.id).first()
    services = []
    for svc in HotelServices.objects.filter(hotel_id=hotel.id).order_by('id'):
        try:
            cost = int(float(re.sub(r'[^0-9.]', '', str(svc.service_cost or '0')) or '0'))
        except Exception:
            cost = 0
        services.append({
            'id': svc.id,
            'name': svc.service_name,
            'description': svc.service_description,
            'cost': cost,
            'payment_timing': 'payable_at_resort',
        })

    base = settings.BASE_URL.rstrip('/')
    data = {
        'hotel_id': hotel.id,
        'hotel_chain': hotel.hotel_chain.hotel_chain_name if hotel.hotel_chain else '',
        'name': hotel.hotel_name,
        'star_rating': hotel.star_ratings_star_rating,
        'description': hotel.hotel_description,
        'contact_number': hotel.hotel_contact_number,
        'email': hotel.hotel_email_address,
        'website': hotel.hotel_website,
        'address': {
            'line1': hotel.address_line1,
            'line2': hotel.address_line2,
            'city': hotel.city,
            'state': hotel.state,
            'country': hotel.country,
            'zipcode': hotel.zipcode,
        },
        'timezone': hotel.timezone,
        'total_floors': hotel.hotel_floor_count,
        'total_rooms': hotel.hotel_room_count,
        'logo_url': (base + detail.hotel_logo.url) if (detail and detail.hotel_logo) else '',
        'banner_url': (base + detail.banner_image.url) if (detail and detail.banner_image) else '',
        'amenities': [a.amenities_name for a in hotel.hotel_amenities.all()],
        'add_on_services': services,
        'meal_plans': [
            {'code': m.short_display_name, 'name': m.display_name}
            for m in MealPlan.objects.filter(hotel_id=hotel.id)
        ],
        'rate_mappings': [
            {'id': rm.id, 'name': rm.rate_plan_name}
            for rm in RateMapping.objects.filter(hotel_id=hotel.id)
        ],
        'taxes': [
            {'id': t.id, 'name': t.taxes_name, 'percent': t.taxes}
            for t in Taxes_Setup.objects.filter(hotels_id=hotel.id)
        ],
        'policies': get_property_policies(hotel),
    }
    return _ok('Property profile fetched', data)


@api_view(['GET'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def get_media(request):
    """
    Lightweight LLM tool-calling endpoint to fetch property and room images
    WITHOUT requiring check-in/check-out dates or meal plans.

    Query params:
      - hotel_id (default 1)
      - room_type_id (optional int)
      - room_name (optional case-insensitive substring, e.g. 'cheetal')
    """
    try:
        hotel_id = int(request.GET.get('hotel_id', 1))
        room_type_id = int(request.GET['room_type_id']) if request.GET.get('room_type_id') else None
    except (TypeError, ValueError):
        return _err('Invalid hotel_id or room_type_id')

    ensure_hotel_allowed(request, hotel_id, scope='read')
    hotel = _get_hotel(hotel_id)
    if not hotel:
        return _err('Hotel not found', code=status.HTTP_404_NOT_FOUND)

    room_name_q = (request.GET.get('room_name') or '').strip()
    detail = PropertyDetail.objects.filter(hotel_id=hotel.id).first()
    base = settings.BASE_URL.rstrip('/')

    rt_qs = RoomType.objects.filter(hotel_id=hotel.id).prefetch_related(
        'roomtypedetail', 'roomtypeinclusion', 'room_amenities'
    ).order_by('id')
    if room_type_id:
        rt_qs = rt_qs.filter(id=room_type_id)
    if room_name_q:
        rt_qs = rt_qs.filter(room_type_name__icontains=room_name_q)

    rooms_media = []
    for rt in rt_qs:
        rd = rt.roomtypedetail.first()
        img_url = (base + rt.room_image_url.url) if rt.room_image_url else ''
        rooms_media.append({
            'room_type_id': rt.id,
            'name': rt.room_type_name,
            'abbreviation': rt.room_type_abbreviation,
            'image_url': img_url,
            'markdown_image': f'![{rt.room_type_name}]({img_url})' if img_url else '',
            'room_size': rd.room_size if rd else None,
            'base_cost': rt.room_cost,
            'description': rt.room_type_description,
            'amenities': [a.amenities_name for a in rt.room_amenities.all()],
        })

    if (room_type_id or room_name_q) and not rooms_media:
        return _err('No matching room type found for this hotel', code=status.HTTP_404_NOT_FOUND)

    logo_url = (base + detail.hotel_logo.url) if (detail and detail.hotel_logo) else ''
    banner_url = (base + detail.banner_image.url) if (detail and detail.banner_image) else ''

    data = {
        'hotel_id': hotel.id,
        'hotel_name': hotel.hotel_name,
        'property_images': [
            item for item in [
                {'type': 'banner', 'label': f'{hotel.hotel_name} Banner', 'image_url': banner_url, 'markdown_image': f'![{hotel.hotel_name}]({banner_url})'} if banner_url else None,
                {'type': 'logo', 'label': f'{hotel.hotel_name} Logo', 'image_url': logo_url, 'markdown_image': f'![{hotel.hotel_name} Logo]({logo_url})'} if logo_url else None,
            ] if item
        ],
        'room_images': rooms_media,
        'total_room_images': len(rooms_media),
    }
    return _ok('Media fetched', data)


@api_view(['GET'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def check_availability(request):
    """
    Search live availability with exact weekday-aware pricing, occupancy fit,
    room images, inclusions, amenities, add-on services, and booking policies.
    """
    try:
        hotel_id = int(request.GET.get('hotel_id', 1))
        check_in = parse_date(request.GET.get('check_in'), 'check_in')
        check_out = parse_date(request.GET.get('check_out'), 'check_out')
        adults = max(1, int(request.GET.get('adults', 2)))
        children = max(0, int(request.GET.get('children', 0)))
        num_rooms = max(1, int(request.GET.get('num_rooms', 1)))
        child_ages = parse_child_ages(request.GET.get('child_ages'))
        meal_plan = request.GET.get('meal_plan', 'CP')
        rate_mapping_id = request.GET.get('rate_mapping_id')
        rate_mapping_id = int(rate_mapping_id) if rate_mapping_id else None
        if check_out <= check_in:
            return _err('check_out must be after check_in')
    except Exception as e:
        return _err('Invalid query parameters', e)

    ensure_hotel_allowed(request, hotel_id, scope='read')
    hotel = _get_hotel(hotel_id)
    if not hotel:
        return _err('Hotel not found', code=status.HTTP_404_NOT_FOUND)

    try:
        meal_plan = normalize_meal_plan(meal_plan, hotel_id=hotel.id)
    except ValueError as e:
        return _err(str(e), code=status.HTTP_400_BAD_REQUEST)

    room_types = RoomType.objects.filter(hotel_id=hotel.id).prefetch_related(
        'roomtypedetail', 'roomtypeinclusion', 'room_terms_condition', 'room_amenities', 'meal_plan'
    )

    available_options = []
    for rt in room_types:
        assigned, avail_count = pick_available_rooms(hotel.id, rt.id, check_in, check_out, count=num_rooms)
        if avail_count < num_rooms:
            continue

        quote = calculate_quote(
            hotel=hotel,
            room_type=rt,
            check_in=check_in,
            check_out=check_out,
            meal_plan=meal_plan,
            num_rooms=num_rooms,
            adults=adults,
            children=children,
            child_ages=child_ages,
            rate_mapping_id=rate_mapping_id,
        )
        summary = serialize_room_type_summary(rt)
        summary['available_rooms_count'] = avail_count
        summary['sample_available_room_numbers'] = [r.room_number for r in assigned]
        summary['fits_requested_occupancy'] = quote['occupancy']['fits_room']
        summary['quote'] = quote
        available_options.append(summary)

    data = {
        'hotel_id': hotel.id,
        'hotel_name': hotel.hotel_name,
        'star_rating': hotel.star_ratings_star_rating,
        'city': hotel.city,
        'check_in': check_in.isoformat(),
        'check_out': check_out.isoformat(),
        'nights': (check_out - check_in).days,
        'check_in_weekday': check_in.strftime('%A'),
        'check_out_weekday': check_out.strftime('%A'),
        'requested': {
            'adults': adults,
            'children': children,
            'child_ages': child_ages,
            'num_rooms': num_rooms,
            'meal_plan': str(meal_plan).upper(),
        },
        'policies': get_property_policies(hotel),
        'available_room_types': available_options,
        'available_room_type_count': len(available_options),
    }
    return _ok('Availability and quotes fetched', data)


@api_view(['POST'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def get_quote(request):
    """Deterministic itemized quote including GST, extra mattress, add-on services & 50% advance."""
    payload = request.data
    try:
        hotel_id = int(payload.get('hotel_id', 1))
        room_type_id = int(payload['room_type_id'])
        check_in = parse_date(payload.get('check_in'), 'check_in')
        check_out = parse_date(payload.get('check_out'), 'check_out')
        adults = max(1, int(payload.get('adults', 2)))
        children = max(0, int(payload.get('children', 0)))
        child_ages = parse_child_ages(payload.get('child_ages'))
        num_rooms = max(1, int(payload.get('num_rooms', 1)))
        extra_mattress_count = max(0, int(payload.get('extra_mattress_count', 0)))
        meal_plan = payload.get('meal_plan', 'CP')
        rate_mapping_id = int(payload['rate_mapping_id']) if payload.get('rate_mapping_id') else None
        service_ids = [int(x) for x in (payload.get('service_ids') or [])]
        discount_pct = float(payload.get('discount_pct', 0) or 0)
    except Exception as e:
        return _err('Invalid quote payload', e)

    ensure_hotel_allowed(request, hotel_id, scope='quote')
    hotel = _get_hotel(hotel_id)
    if not hotel:
        return _err('Hotel not found', code=status.HTTP_404_NOT_FOUND)
    rt = RoomType.objects.filter(id=room_type_id, hotel_id=hotel.id).first()
    if not rt:
        return _err('Room type not found for this hotel', code=status.HTTP_404_NOT_FOUND)

    _, avail_count = pick_available_rooms(hotel.id, rt.id, check_in, check_out, count=num_rooms)
    try:
        quote = calculate_quote(
            hotel=hotel,
            room_type=rt,
            check_in=check_in,
            check_out=check_out,
            meal_plan=meal_plan,
            num_rooms=num_rooms,
            adults=adults,
            children=children,
            child_ages=child_ages,
            extra_mattress_count=extra_mattress_count,
            rate_mapping_id=rate_mapping_id,
            service_ids=service_ids,
            discount_pct=discount_pct,
        )
    except ValueError as e:
        return _err(str(e), code=status.HTTP_400_BAD_REQUEST)

    return _ok('Quote calculated', {
        'hotel_id': hotel.id,
        'hotel_name': hotel.hotel_name,
        'room_type': serialize_room_type_summary(rt),
        'available_rooms_count': avail_count,
        'is_available': avail_count >= num_rooms,
        'quote': quote,
        'policies': get_property_policies(hotel),
    })


@api_view(['POST'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def reserve_room(request):
    """
    Atomic reservation creation for the AI agent (double-booking protected).
    Recalculates pricing server-side, selects free room(s) (honoring ground-floor
    preference), and creates Guest + Booking(s) + pending OrderDetail (50% advance).
    """
    payload = request.data
    try:
        hotel_id = int(payload.get('hotel_id', 1))
        room_type_id = int(payload['room_type_id'])
        check_in = parse_date(payload.get('check_in'), 'check_in')
        check_out = parse_date(payload.get('check_out'), 'check_out')
        adults = max(1, int(payload.get('adults', 2)))
        children = max(0, int(payload.get('children', 0)))
        child_ages = parse_child_ages(payload.get('child_ages'))
        num_rooms = max(1, int(payload.get('num_rooms', 1)))
        extra_mattress_count = max(0, int(payload.get('extra_mattress_count', 0)))
        meal_plan = str(payload.get('meal_plan', 'CP')).upper()
        rate_mapping_id = int(payload['rate_mapping_id']) if payload.get('rate_mapping_id') else None
        service_ids = [int(x) for x in (payload.get('service_ids') or [])]
        discount_pct = float(payload.get('discount_pct', 0) or 0)

        guest_data = payload.get('guest') or {}
        first_name = str(guest_data.get('first_name', '')).strip()
        last_name = str(guest_data.get('last_name', '')).strip()
        phone = str(guest_data.get('phone', '')).strip()
        email = str(guest_data.get('email', '')).strip()
        special_requests = str(payload.get('special_requests', '')).strip()
        complimentary_perk = str(payload.get('complimentary_perk', '')).strip()
        if not first_name or not phone or not email:
            return _err('guest.first_name, guest.phone, and guest.email are required')
    except Exception as e:
        return _err('Invalid reservation payload', e)

    ensure_hotel_allowed(request, hotel_id, scope='reserve')
    prefer_ground_floor = 'ground' in special_requests.lower() or 'lower' in special_requests.lower()

    with transaction.atomic():
        # Row-level lock on the Hotel serializes concurrent reservations per property
        hotel = Hotel.objects.select_for_update().filter(id=hotel_id).first()
        if not hotel:
            return _err('Hotel not found', code=status.HTTP_404_NOT_FOUND)
        rt = RoomType.objects.filter(id=room_type_id, hotel_id=hotel.id).first()
        if not rt:
            return _err('Room type not found for this hotel', code=status.HTTP_404_NOT_FOUND)

        assigned_rooms, avail_count = pick_available_rooms(
            hotel.id, rt.id, check_in, check_out, count=num_rooms, prefer_ground_floor=prefer_ground_floor
        )
        if avail_count < num_rooms:
            return _err(
                f'Only {avail_count} room(s) available for {rt.room_type_name} between {check_in} and {check_out}.',
                code=status.HTTP_409_CONFLICT,
            )

        try:
            quote = calculate_quote(
                hotel=hotel,
                room_type=rt,
                check_in=check_in,
                check_out=check_out,
                meal_plan=meal_plan,
                num_rooms=num_rooms,
                adults=adults,
                children=children,
                child_ages=child_ages,
                extra_mattress_count=extra_mattress_count,
                rate_mapping_id=rate_mapping_id,
                service_ids=service_ids,
                discount_pct=discount_pct,
            )
        except ValueError as e:
            return _err(str(e), code=status.HTTP_400_BAD_REQUEST)

        if not quote['occupancy']['fits_room']:
            return _err(
                f"Occupancy ({adults} adults, {children} children) exceeds capacity for {num_rooms} x {rt.room_type_name}.",
                code=status.HTTP_400_BAD_REQUEST,
            )

        # Compose structured special requests note for PMS front desk
        notes = []
        if special_requests:
            notes.append(special_requests)
        if child_ages:
            notes.append(f"Child ages: {', '.join(str(a) for a in child_ages)}")
        if extra_mattress_count:
            notes.append(f"Extra mattress: {extra_mattress_count}")
        if complimentary_perk:
            notes.append(f"Complimentary perk: {complimentary_perk}")
        if quote['selected_services']:
            svc_txt = ', '.join(f"{s['name']} (₹{s['cost']} payable at resort)" for s in quote['selected_services'])
            notes.append(f"Add-ons: {svc_txt}")
        ref_code = f"AI-{uuid.uuid4().hex[:8].upper()}"
        notes.append(f"Booking Ref: {ref_code} (Source: Ima CRM AI Agent)")

        guest = Guest.objects.create(
            hotel_id=hotel,
            guest_first_name=first_name[:45],
            guest_last_name=last_name[:45],
            guest_contact_number=phone[:20],
            guest_email_address=email[:45],
            guest_special_requests=' | '.join(notes),
            guest_booking_date=check_in,
            guest_checkout_date=check_out,
        )

        # Store 50% advance pending payment in OrderDetail
        order = OrderDetail.objects.create(
            customer_email=email,
            amount=quote['advance_amount'],
            stripe_payment_intent=f"pending_{ref_code}",
            has_paid=False,
            total_room=str(num_rooms),
            guests=guest,
            hotel_id=hotel,
        )

        per_room_taxable = round(quote['taxable_amount'] / num_rooms)
        per_room_tax = round(quote['gst_amount'] / num_rooms)
        per_room_total = round(quote['total_incl_tax'] / num_rooms)
        bookings_created = []
        for room_obj in assigned_rooms:
            b = Booking.objects.create(
                booking_date=datetime.date.today(),
                duration_of_stay=str(quote['nights']),
                check_in_date=check_in,
                check_out_date=check_out,
                booking_payment_type='AI Agent (50% Advance Pending)',
                total_rooms_booked='1',
                hotel_id=hotel,
                taxable_amount=str(per_room_taxable),
                total_tax=str(per_room_tax),
                total_amount=str(per_room_total),
                adults=str(adults if num_rooms == 1 else max(1, adults // num_rooms)),
                children=str(children if num_rooms == 1 else children // num_rooms),
                infants='0',
                check_in_time=hotel.check_in_time or datetime.time(14, 0),
                check_out_time=hotel.check_out_time or datetime.time(11, 0),
                room_number=str(room_obj.room_number),
                guests=guest,
                property_name=hotel.hotel_name,
                room_categories=rt.room_type_name,
                meal_plan=meal_plan,
                booking_email=email,
            )
            bookings_created.append({'booking_id': b.id, 'room_number': room_obj.room_number})

    return _ok('Reservation created (pending advance payment)', {
        'booking_ref': ref_code,
        'payment_status': 'PENDING_ADVANCE',
        'payment_link': None,  # Populated by Ima CRM payment gateway (Razorpay/Stripe/UPI)
        'guest_id': guest.id,
        'order_id': order.id,
        'bookings': bookings_created,
        'hotel_name': hotel.hotel_name,
        'room_type': rt.room_type_name,
        'ground_floor_requested': prefer_ground_floor,
        'notes': ' | '.join(notes),
        'quote': quote,
        'policies': get_property_policies(hotel),
    }, code=status.HTTP_201_CREATED)


@api_view(['GET'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def get_booking_status(request, booking_id):
    """Fetch booking and payment status by booking ID."""
    booking = Booking.objects.select_related('guests', 'hotel_id').filter(id=booking_id).first()
    if not booking:
        return _err('Booking not found', code=status.HTTP_404_NOT_FOUND)
    ensure_hotel_allowed(request, booking.hotel_id_id, scope='read')
    order = OrderDetail.objects.filter(guests=booking.guests).order_by('-id').first()
    policies = get_property_policies(booking.hotel_id)
    penalty, penalty_note = get_cancellation_penalty(booking, policies)

    return _ok('Booking status fetched', {
        'booking_id': booking.id,
        'hotel_id': booking.hotel_id_id,
        'hotel_name': booking.property_name,
        'room_category': booking.room_categories,
        'room_number': booking.room_number,
        'check_in': booking.check_in_date.isoformat(),
        'check_out': booking.check_out_date.isoformat(),
        'nights': booking.duration_of_stay,
        'meal_plan': booking.meal_plan,
        'total_amount': booking.total_amount,
        'guest': {
            'id': booking.guests_id,
            'name': f"{booking.guests.guest_first_name or ''} {booking.guests.guest_last_name or ''}".strip(),
            'phone': booking.guests.guest_contact_number,
            'email': booking.guests.guest_email_address,
            'special_requests': booking.guests.guest_special_requests,
        },
        'payment': {
            'order_id': order.id if order else None,
            'status': 'CONFIRMED' if (order and order.has_paid) else 'PENDING_ADVANCE',
            'advance_amount': order.amount if order else None,
            'reference': order.stripe_payment_intent if order else None,
        },
        'cancellation_preview': {
            'penalty_amount': penalty,
            'note': penalty_note,
        },
    })


@api_view(['POST'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def confirm_payment(request, booking_id):
    """Mark advance payment as received (called by Ima CRM after payment webhook)."""
    payment_ref = str(request.data.get('payment_ref', '')).strip()
    if not payment_ref:
        return _err('payment_ref is required')

    with transaction.atomic():
        booking = Booking.objects.select_related('guests').filter(id=booking_id).first()
        if not booking:
            return _err('Booking not found', code=status.HTTP_404_NOT_FOUND)
        ensure_hotel_allowed(request, booking.hotel_id_id, scope='confirm_payment')
        order = OrderDetail.objects.select_for_update().filter(guests=booking.guests).order_by('-id').first()
        if not order:
            return _err('No payment order found for this booking', code=status.HTTP_404_NOT_FOUND)
        order.has_paid = True
        order.stripe_payment_intent = payment_ref[:200]
        order.save(update_fields=['has_paid', 'stripe_payment_intent'])

        Booking.objects.filter(guests=booking.guests).update(booking_payment_type='AI Agent (Confirmed)')

    return _ok('Payment confirmed', {
        'booking_id': booking.id,
        'order_id': order.id,
        'payment_status': 'CONFIRMED',
        'payment_ref': order.stripe_payment_intent,
        'advance_amount_paid': order.amount,
    })


@api_view(['POST'])
@authentication_classes([SafeJWTAuthentication])
@permission_classes([PartnerKeyOrJWT])
def cancel_booking(request, booking_id):
    """Cancel a booking, compute cancellation penalty, and immediately release room inventory."""
    with transaction.atomic():
        booking = Booking.objects.select_related('hotel_id', 'guests').filter(id=booking_id).first()
        if not booking:
            return _err('Booking not found', code=status.HTTP_404_NOT_FOUND)
        ensure_hotel_allowed(request, booking.hotel_id_id, scope='cancel')
        policies = get_property_policies(booking.hotel_id)
        penalty, note = get_cancellation_penalty(booking, policies)
        room_num = booking.room_number
        ci = booking.check_in_date.isoformat()
        co = booking.check_out_date.isoformat()
        booking.delete()

    return _ok('Booking cancelled and room released', {
        'cancelled_booking_id': booking_id,
        'released_room_number': room_num,
        'check_in': ci,
        'check_out': co,
        'cancellation_penalty': penalty,
        'policy_note': note,
    })
