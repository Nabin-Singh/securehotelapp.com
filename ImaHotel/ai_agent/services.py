"""
Deterministic pricing, policy, availability, and floor-preference helpers
for the Ima CRM AI Reservation Agent.
"""
import datetime
import os
import re
from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings

from bookings.models import Booking
from hotel.models import Hotel, HotelServices
from mealplan.models import MealPlan
from rate_mapping.models import RateMapping
from rate_plan.models import RatePlan
from rooms.models import RoomNumber, RoomType
from tax_setup.models import Taxes_Setup


def _env_int(name, default):
    try:
        return int(os.getenv(name, str(default)).strip())
    except ValueError:
        return default


def get_property_policies(hotel):
    """
    Returns explicit, grounded booking policies for the AI agent so the LLM
    never invents discount rules, child ages, or cancellation terms.
    Override defaults globally via .env variables.
    """
    child_free_max_age = _env_int('AGENT_CHILD_FREE_MAX_AGE', 8)
    advance_pct = _env_int('AGENT_ADVANCE_PERCENT', 50)
    free_cancel_days = _env_int('AGENT_FREE_CANCEL_DAYS', 7)
    max_discount_pct = _env_int('AGENT_MAX_DISCOUNT_PCT', 0)
    complimentary_perk = os.getenv(
        'AGENT_COMPLIMENTARY_PERK',
        'Complimentary dinner once during stay (for eligible bookings, subject to management approval)',
    ).strip()

    return {
        'currency': os.getenv('AGENT_DEFAULT_CURRENCY', 'INR'),
        'check_in_time': hotel.check_in_time.strftime('%H:%M') if hotel.check_in_time else '14:00',
        'check_out_time': hotel.check_out_time.strftime('%H:%M') if hotel.check_out_time else '11:00',
        'check_in_label': hotel.check_in_time.strftime('%I:%M %p').lstrip('0') if hotel.check_in_time else '2:00 PM',
        'check_out_label': hotel.check_out_time.strftime('%I:%M %p').lstrip('0') if hotel.check_out_time else '11:00 AM',
        'child_policy': {
            'free_under_age': child_free_max_age,
            'free_child_count': 1,
            'note': (
                f'1 child under {child_free_max_age} years stays free when sharing existing bed. '
                f'Extra mattress is charged separately per night plus taxes.'
            ),
        },
        'cancellation_policy': {
            'free_cancellation_days_before_checkin': free_cancel_days,
            'late_cancellation_penalty': '1_night_room_charge',
            'note': (
                f'Free cancellation up to {free_cancel_days} days before check-in. '
                f'After that, one night room charge is deducted.'
            ),
        },
        'payment_policy': {
            'advance_percent': advance_pct,
            'balance_due': 'at_check_in',
            'note': f'{advance_pct}% advance required to confirm booking; remaining balance payable at check-in.',
        },
        'discount_policy': {
            'max_discount_percent': max_discount_pct,
            'discount_allowed': max_discount_pct > 0,
            'complimentary_perk_option': complimentary_perk,
            'note': (
                f'Up to {max_discount_pct}% discount allowed.'
                if max_discount_pct > 0
                else f'Rate discounts are not allowed. You may offer: {complimentary_perk}.'
            ),
        },
        'id_requirement': 'Valid government photo ID is mandatory for all adult guests at check-in.',
    }


def parse_date(value, field_name):
    if not value:
        raise ValueError(f'{field_name} is required (YYYY-MM-DD)')
    return datetime.datetime.strptime(str(value).strip(), '%Y-%m-%d').date()


def parse_child_ages(raw):
    if raw is None or raw == '':
        return []
    if isinstance(raw, list):
        items = raw
    else:
        items = [x.strip() for x in str(raw).split(',') if x.strip()]
    ages = []
    for item in items:
        age = int(item)
        if age < 0 or age > 17:
            raise ValueError('child_ages values must be between 0 and 17')
        ages.append(age)
    return ages


def get_booked_room_numbers(hotel_id, check_in, check_out):
    raw_booked = Booking.objects.filter(
        hotel_id_id=hotel_id,
        check_in_date__lt=check_out,
        check_out_date__gt=check_in,
    ).values_list('room_number', flat=True).distinct()

    booked = set()
    for val in raw_booked:
        if val is None:
            continue
        try:
            booked.add(int(str(val).strip()))
        except ValueError:
            continue
    return booked


def pick_available_rooms(hotel_id, room_type_id, check_in, check_out, count=1, prefer_ground_floor=False):
    booked = get_booked_room_numbers(hotel_id, check_in, check_out)
    qs = RoomNumber.objects.filter(
        hotels_id=hotel_id,
        room_type_id=room_type_id,
    ).exclude(room_number__in=booked).order_by('room_number')

    rooms = list(qs)
    if prefer_ground_floor:
        # Prefer lowest room numbers (e.g., 101-199 = ground/first floor)
        rooms.sort(key=lambda r: (r.room_number // 100, r.room_number))
    return rooms[:count], len(rooms)


def get_active_tax_slab(hotel_id, nightly_avg):
    """
    Pick the best-matching GST slab from Taxes_Setup for the hotel.
    For Indian GST convention: if >= 7500 INR use highest slab (18%), else lowest (12%).
    """
    slabs = []
    for t in Taxes_Setup.objects.filter(hotels_id=hotel_id):
        try:
            pct = float(str(t.taxes).replace('%', '').strip())
            slabs.append((pct, t.taxes_name or f'Tax {pct}%'))
        except (TypeError, ValueError):
            continue
    if not slabs:
        return 0.0, 'No Tax Configured'
    slabs.sort(key=lambda x: x[0])
    if nightly_avg >= 7500:
        return slabs[-1]
    return slabs[0]


def get_rate_mapping(hotel_id, rate_mapping_id=None):
    if rate_mapping_id:
        return RateMapping.objects.filter(hotel_id=hotel_id, id=rate_mapping_id).first()
    # In this PMS default_status=False is used by rate_planner as the primary BAR plan
    bar = RateMapping.objects.filter(hotel_id=hotel_id, rate_plan_name__icontains='Best Available').first()
    if bar:
        return bar
    return RateMapping.objects.filter(hotel_id=hotel_id).order_by('default_status', 'id').first()


MEAL_PLAN_ALIASES = {
    'ep': 'EP',
    'room only': 'EP',
    'roomonly': 'EP',
    'european plan': 'EP',
    'no meals': 'EP',
    'cp': 'CP',
    'breakfast': 'CP',
    'breakfast only': 'CP',
    'breakfast included': 'CP',
    'bed & breakfast': 'CP',
    'bed and breakfast': 'CP',
    'bnb': 'CP',
    'continental plan': 'CP',
    'map': 'MAP',
    'half board': 'MAP',
    'halfboard': 'MAP',
    'breakfast & dinner': 'MAP',
    'breakfast and dinner': 'MAP',
    'breakfast + dinner': 'MAP',
    'modified american plan': 'MAP',
    'ap': 'AP',
    'full board': 'AP',
    'fullboard': 'AP',
    'all meals': 'AP',
    'all inclusive': 'AP',
    'american plan': 'AP',
}


def normalize_meal_plan(raw, hotel_id=None):
    """
    Normalize friendly meal plan names (e.g. 'Full board', 'Breakfast only')
    to canonical codes (EP, CP, MAP, AP). Raises ValueError on unknown input.
    """
    text = re.sub(r'\s+', ' ', str(raw or 'CP').strip().lower())
    if text in MEAL_PLAN_ALIASES:
        return MEAL_PLAN_ALIASES[text]
    if hotel_id is not None:
        mp = MealPlan.objects.filter(hotel_id=hotel_id).filter(
            short_display_name__iexact=text
        ).first() or MealPlan.objects.filter(hotel_id=hotel_id).filter(
            display_name__iexact=text
        ).first()
        if mp and mp.short_display_name:
            return mp.short_display_name.upper().strip()
    raise ValueError(
        f"Unknown meal_plan '{raw}'. Use one of: EP (Room Only), CP (Bed & Breakfast), "
        f"MAP (Half Board / Breakfast & Dinner), or AP (Full Board / All Meals)."
    )


def _round_inr(value):
    return int(Decimal(str(value)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def calculate_quote(
    hotel,
    room_type,
    check_in,
    check_out,
    meal_plan='CP',
    num_rooms=1,
    adults=2,
    children=0,
    child_ages=None,
    extra_mattress_count=0,
    rate_mapping_id=None,
    service_ids=None,
    discount_pct=0,
):
    """
    Server-side deterministic quote calculator (never lets LLM invent totals/taxes).
    """
    if check_out <= check_in:
        raise ValueError('check_out must be after check_in')
    nights = (check_out - check_in).days
    child_ages = child_ages or []
    policies = get_property_policies(hotel)

    # Validate discount bounds against policy
    max_disc = policies['discount_policy']['max_discount_percent']
    discount_pct = max(0.0, float(discount_pct or 0))
    if discount_pct > max_disc:
        raise ValueError(
            f'Requested discount ({discount_pct}%) exceeds maximum allowed ({max_disc}%). '
            f'{policies["discount_policy"]["note"]}'
        )

    rm = get_rate_mapping(hotel.id, rate_mapping_id)
    meal_plan_code = normalize_meal_plan(meal_plan, hotel_id=hotel.id)

    # Load all RatePlan rows for this room_type & meal plan keyed by weekday
    rate_rows = {}
    if rm:
        for rp in RatePlan.objects.filter(
            hotel_id=hotel.id,
            rate_mapping_id=rm.id,
            room_type_id=room_type.id,
            meal_plan_name__iexact=meal_plan_code,
        ):
            if rp.weekday:
                rate_rows[rp.weekday.strip().lower()] = rp

    # Base occupancy per room (default 2)
    rt_detail = room_type.roomtypedetail.first()
    base_occ = rt_detail.base_occupancy if (rt_detail and rt_detail.base_occupancy) else 2
    max_adults = (rt_detail.max_adults if (rt_detail and rt_detail.max_adults) else 3) * num_rooms
    max_children = (rt_detail.max_children if (rt_detail and rt_detail.max_children) else 2) * num_rooms
    max_pax = (rt_detail.max_pax if (rt_detail and rt_detail.max_pax) else 4) * num_rooms

    extra_adults = max(0, adults - (base_occ * num_rooms))
    child_free_age = policies['child_policy']['free_under_age']
    free_children = 0
    chargeable_children = 0
    if child_ages:
        for age in child_ages:
            if age < child_free_age and free_children < policies['child_policy']['free_child_count'] * num_rooms:
                free_children += 1
            else:
                chargeable_children += 1
    else:
        # Without ages, assume 1 child shares bed free per policy
        free_children = min(children, policies['child_policy']['free_child_count'] * num_rooms)
        chargeable_children = max(0, children - free_children)

    nightly_breakdown = []
    room_subtotal = 0
    extra_adult_total = 0
    extra_child_total = 0
    extra_mattress_total = 0
    extra_person_rate_sample = 0
    extra_child_rate_sample = 0

    for i in range(nights):
        stay_date = check_in + datetime.timedelta(days=i)
        weekday_name = stay_date.strftime('%A')
        rp = rate_rows.get(weekday_name.lower())

        base_night = (rp.single if (adults == 1 and num_rooms == 1 and rp and rp.single) else (rp.double if (rp and rp.double) else (room_type.room_cost or 0)))
        ep_rate = rp.extra_person if (rp and rp.extra_person is not None) else 2500
        ec_rate = rp.extra_child if (rp and rp.extra_child is not None) else 1500
        extra_person_rate_sample = ep_rate
        extra_child_rate_sample = ec_rate

        night_room = base_night * num_rooms
        night_ea = ep_rate * extra_adults
        night_ec = ec_rate * chargeable_children
        night_em = ec_rate * int(extra_mattress_count or 0)

        room_subtotal += night_room
        extra_adult_total += night_ea
        extra_child_total += night_ec
        extra_mattress_total += night_em

        nightly_breakdown.append({
            'date': stay_date.isoformat(),
            'weekday': weekday_name,
            'rate_per_room': base_night,
            'num_rooms': num_rooms,
            'line_total': night_room,
        })

    gross_taxable = room_subtotal + extra_adult_total + extra_child_total + extra_mattress_total
    discount_amount = _round_inr(gross_taxable * (discount_pct / 100.0))
    taxable_amount = gross_taxable - discount_amount

    nightly_avg = (taxable_amount / max(1, nights * num_rooms))
    gst_pct, gst_label = get_active_tax_slab(hotel.id, nightly_avg)
    gst_amount = _round_inr(taxable_amount * (gst_pct / 100.0))
    room_total_incl_tax = taxable_amount + gst_amount

    advance_pct = policies['payment_policy']['advance_percent']
    advance_amount = _round_inr(room_total_incl_tax * (advance_pct / 100.0))
    balance_at_checkin = room_total_incl_tax - advance_amount

    # Optional hotel add-on services (e.g., Airport Pickup — payable at resort)
    selected_services = []
    services_total = 0
    if service_ids:
        for svc in HotelServices.objects.filter(hotel_id=hotel.id, id__in=service_ids):
            try:
                cost = _round_inr(re.sub(r'[^0-9.]', '', str(svc.service_cost or '0')) or '0')
            except Exception:
                cost = 0
            services_total += cost
            selected_services.append({
                'id': svc.id,
                'name': svc.service_name,
                'description': svc.service_description,
                'cost': cost,
                'payment_timing': 'payable_at_resort',
            })

    return {
        'currency': policies['currency'],
        'rate_plan_mapping': rm.rate_plan_name if rm else 'Base Room Rate',
        'rate_mapping_id': rm.id if rm else None,
        'meal_plan': meal_plan_code,
        'check_in': check_in.isoformat(),
        'check_out': check_out.isoformat(),
        'nights': nights,
        'num_rooms': num_rooms,
        'occupancy': {
            'adults': adults,
            'children': children,
            'child_ages': child_ages,
            'free_children': free_children,
            'chargeable_children': chargeable_children,
            'extra_adults': extra_adults,
            'extra_mattress_count': int(extra_mattress_count or 0),
            'fits_room': (adults <= max_adults and children <= max_children and (adults + children) <= max_pax),
            'max_adults': max_adults,
            'max_children': max_children,
            'max_pax': max_pax,
            'extra_person_rate_per_night': extra_person_rate_sample,
            'extra_mattress_rate_per_night': extra_child_rate_sample,
        },
        'nightly_rates': nightly_breakdown,
        'room_subtotal': room_subtotal,
        'extra_adult_charges': extra_adult_total,
        'extra_child_charges': extra_child_total,
        'extra_mattress_charges': extra_mattress_total,
        'discount_percent': discount_pct,
        'discount_amount': discount_amount,
        'taxable_amount': taxable_amount,
        'tax_name': gst_label,
        'gst_percent': gst_pct,
        'gst_amount': gst_amount,
        'total_incl_tax': room_total_incl_tax,
        'advance_percent': advance_pct,
        'advance_amount': advance_amount,
        'balance_at_checkin': balance_at_checkin,
        'selected_services': selected_services,
        'services_payable_at_resort': services_total,
    }


def serialize_room_type_summary(rt):
    detail = rt.roomtypedetail.first()
    inclusions = [i.inclusions_details for i in rt.roomtypeinclusion.all() if i.inclusions_details]
    terms = [t.terms_conditions_details for t in rt.room_terms_condition.all() if t.terms_conditions_details]
    return {
        'room_type_id': rt.id,
        'name': rt.room_type_name,
        'abbreviation': rt.room_type_abbreviation,
        'base_cost': rt.room_cost,
        'description': rt.room_type_description,
        'image_url': (settings.BASE_URL.rstrip('/') + rt.room_image_url.url) if rt.room_image_url else '',
        'smoke_friendly': rt.smoke_friendly,
        'pet_friendly': rt.pet_friendly,
        'room_size': detail.room_size if detail else None,
        'max_adults': detail.max_adults if detail else None,
        'max_children': detail.max_children if detail else None,
        'max_pax': detail.max_pax if detail else None,
        'base_occupancy': detail.base_occupancy if detail else 2,
        'amenities': [a.amenities_name for a in rt.room_amenities.all()],
        'meal_plans': [
            {'code': m.short_display_name, 'name': m.display_name}
            for m in rt.meal_plan.all()
        ],
        'inclusions': inclusions,
        'terms_and_cancellation': terms,
    }


def get_cancellation_penalty(booking, policies):
    """
    Free cancellation up to `free_cancellation_days_before_checkin` days before check-in.
    After that, 1 night room charge (average per night of taxable_amount) is deducted.
    """
    today = datetime.date.today()
    days_before = (booking.check_in_date - today).days
    free_days = policies['cancellation_policy']['free_cancellation_days_before_checkin']
    if days_before >= free_days:
        return 0, f'Free cancellation ({days_before} days before check-in; >= {free_days} days required).'
    nights = max(1, int(booking.duration_of_stay or 1))
    try:
        taxable = float(booking.taxable_amount or booking.total_amount or 0)
    except ValueError:
        taxable = 0.0
    penalty = _round_inr(taxable / nights)
    return penalty, (
        f'Late cancellation ({days_before} days before check-in; < {free_days} days required). '
        f'One night charge applies.'
    )
