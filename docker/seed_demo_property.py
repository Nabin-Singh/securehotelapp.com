"""
Idempotent demo property seeder for Grand Heritage Resort (Jim Corbett, Choi).

Creates under owner@securehotelapp.com:
  - HotelChain: Grand Heritage Group
  - Hotel: Grand Heritage Resort (4-star luxury resort, Choi, Jim Corbett)
  - PropertyDetail (with banner image), HotelServices, Amenities, MealPlan, Taxes_Setup
  - 5 RoomTypes using room names & images from roarresort.com (4 rooms each = 20 rooms):
      1. Cheetal Room  (101-104)
      2. Sambar Room   (201-204)
      3. Leopard Room  (301-304)
      4. Tusker Room   (401-404)
      5. Tiger Suites  (501-504)
  - RateMapping + weekday RatePlans (Monday-Sunday) for all 5 room types x 4 meal plans
  - 50% inventory open across all 12 months of 2027 (synthetic demo hold bookings on
    2 of 4 rooms per category = 10 rooms occupied / 10 rooms available every month)
  - Sample confirmed & pending guest payments so Dashboard / Invoice PDF/Excel demos work

Run inside the container:
  DJANGO_SETTINGS_MODULE=ImaHotel.docker_settings python /usr/local/bin/seed_demo_property.py
"""
import calendar
import datetime
import os
import sys

sys.path.insert(0, '/app/ImaHotel')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ImaHotel.docker_settings')

import django
django.setup()

from amenities.models import Amenities
from bookings.models import Booking
from guests.models import Guest
from hotel.models import Hotel, HotelServices, PropertyDetail
from hotelchain.models import HotelChain
from mealplan.models import MealPlan
from payments.models import OrderDetail
from rate_mapping.models import RateMapping
from rate_plan.models import RatePlan
from rooms.models import (
    RoomNumber,
    RoomType,
    RoomTypeDetail,
    RoomTypeInclusion,
    RoomTypeTermsConditions,
)
from tax_setup.models import Taxes_Setup
from user.models import CustomUser

WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

PROPERTY_AMENITIES = [
    'Swimming Pool',
    'Free Wi-Fi',
    'Multi-Cuisine Restaurant',
    'Spa & Wellness Center',
    'Parking',
    '24-Hour Front Desk',
    'Garden / Lawn',
    'Conference & Banquet Hall',
    'Evening Bonfire',
    'Jungle Safari Desk',
]

ROOM_AMENITIES = [
    'Air Conditioning',
    'Private Balcony / Sit-Out',
    'Flat-Screen TV',
    'Tea / Coffee Maker',
    'Mini Fridge',
    'Electronic Safe',
    'Organic Bath Toiletries',
    'Hot & Cold Water 24/7',
    'Hair Dryer',
    'Work Desk',
]

ROOM_SPECS = [
    {
        'name': 'Cheetal Room',
        'abbr': 'CHT',
        'cost': 7500,
        'image': 'pic/grand_heritage_cheetal.jpg',
        'desc': 'Charming nature-facing room at Grand Heritage Resort featuring wooden accents, private sit-out area, modern amenities, and serene garden views near Jim Corbett.',
        'room_size': '380 sq ft',
        'max_adults': 3,
        'max_children': 2,
        'max_pax': 4,
        'base_occ': 2,
        'rooms': [101, 102, 103, 104],
        'hold_rooms': [103, 104],
        'inclusions': 'Welcome drink on arrival, complimentary Wi-Fi, tea/coffee maker, evening hi-tea, and access to swimming pool & lawn games.',
    },
    {
        'name': 'Sambar Room',
        'abbr': 'SMB',
        'cost': 8800,
        'image': 'pic/grand_heritage_sambar.jpg',
        'desc': 'Thoughtfully designed resort accommodation with stylish interiors, spacious bedding, and tranquil views ideal for families and small groups visiting Choi, Jim Corbett.',
        'room_size': '430 sq ft',
        'max_adults': 4,
        'max_children': 2,
        'max_pax': 5,
        'base_occ': 2,
        'rooms': [201, 202, 203, 204],
        'hold_rooms': [203, 204],
        'inclusions': 'Welcome drink on arrival, complimentary Wi-Fi, mini fridge, evening bonfire seating, and swimming pool access.',
    },
    {
        'name': 'Leopard Room',
        'abbr': 'LPD',
        'cost': 10500,
        'image': 'pic/grand_heritage_leopard.jpg',
        'desc': 'Elegant luxury room with contemporary wilderness décor, plush king bed, private balcony overlooking landscaped lawns, and curated eco-friendly bath essentials.',
        'room_size': '480 sq ft',
        'max_adults': 3,
        'max_children': 2,
        'max_pax': 4,
        'base_occ': 2,
        'rooms': [301, 302, 303, 304],
        'hold_rooms': [303, 304],
        'inclusions': 'Welcome drink, complimentary fruit basket, Wi-Fi, morning nature walk, swimming pool access, and priority safari desk assistance.',
    },
    {
        'name': 'Tusker Room',
        'abbr': 'TSK',
        'cost': 12500,
        'image': 'pic/grand_heritage_tusker.jpg',
        'desc': 'Spacious cottage-style accommodation blending refined modern comfort with rustic Corbett charm, generous lounge seating, and peaceful garden surroundings.',
        'room_size': '560 sq ft',
        'max_adults': 3,
        'max_children': 2,
        'max_pax': 5,
        'base_occ': 2,
        'rooms': [401, 402, 403, 404],
        'hold_rooms': [403, 404],
        'inclusions': 'Welcome drink, evening hi-tea & cookies, Wi-Fi, guided bird-watching walk, swimming pool & recreation lounge access.',
    },
    {
        'name': 'Tiger Suites',
        'abbr': 'TGS',
        'cost': 16500,
        'image': 'pic/grand_heritage_tiger_suites.jpg',
        'desc': 'Exclusive luxury family suite featuring expanded living area, private sit-out terrace, premium bath fittings, and elevated views across the landscaped estate.',
        'room_size': '780 sq ft',
        'max_adults': 4,
        'max_children': 2,
        'max_pax': 6,
        'base_occ': 2,
        'rooms': [501, 502, 503, 504],
        'hold_rooms': [503, 504],
        'inclusions': 'VIP welcome drink, fruit platter, dedicated butler assistance, complimentary evening snacks, nature walk, and spa voucher (15% off).',
    },
]

MEAL_PLAN_SPECS = [
    ('Room Only', 'EP', 'EP', 0),
    ('Bed & Breakfast', 'CP', 'CP', 800),
    ('Half Board (Breakfast & Dinner)', 'MAP', 'MAP', 1800),
    ('Full Board (All Meals)', 'AP', 'AP', 2800),
]

DEMO_GUESTS = [
    ('Aarav', 'Sharma', '9811001101', 'aarav.sharma@example.com'),
    ('Priya', 'Nair', '9811001102', 'priya.nair@example.com'),
    ('Rohan', 'Verma', '9811001103', 'rohan.verma@example.com'),
    ('Meera', 'Kapoor', '9811001104', 'meera.kapoor@example.com'),
    ('Vikram', 'Singh', '9811001105', 'vikram.singh@example.com'),
    ('Ananya', 'Patel', '9811001106', 'ananya.patel@example.com'),
]


def seed():
    owner = CustomUser.objects.filter(email='owner@grandheritageresort.demo').first()
    if not owner:
        raise RuntimeError('owner@grandheritageresort.demo not found. Run seed_users.py first.')

    # 1. Hotel Chain
    chain, _ = HotelChain.objects.update_or_create(
        hotel_chain_email_address='reservations@grandheritageresort.demo',
        defaults={
            'user': owner,
            'hotel_chain_name': 'Grand Heritage Group',
            'hotel_chain_contact_number': '9871192979',
            'hotel_chain_website': 'https://grandheritageresort.demo',
            'address_line1': 'Village Choi, Ramnagar',
            'address_line2': 'Jim Corbett National Park Road',
            'city': 'Ramnagar',
            'state': 'Uttarakhand',
            'country': 'India',
            'zipcode': '244715',
        },
    )
    # Assign all Grand Heritage Resort staff accounts to this chain so they see the property
    staff_emails = [
        'manager@grandheritageresort.demo',
        'frontdesk@grandheritageresort.demo',
        'reservations@grandheritageresort.demo',
        'accounts@grandheritageresort.demo',
    ]
    staff_qs = CustomUser.objects.filter(email__in=staff_emails)
    chain.staff_users.set(staff_qs)

    # 2. Amenities
    prop_amenities = []
    for name in PROPERTY_AMENITIES:
        obj, _ = Amenities.objects.get_or_create(amenities_name=name, amenities_type='PROPERTY')
        prop_amenities.append(obj)

    room_amenities = []
    for name in ROOM_AMENITIES:
        obj, _ = Amenities.objects.get_or_create(amenities_name=name, amenities_type='ROOM')
        room_amenities.append(obj)

    # 3. Hotel (Grand Heritage Resort — 4-star luxury resort, Jim Corbett Choi)
    hotel, _ = Hotel.objects.update_or_create(
        hotel_email_address='info@grandheritageresort.demo',
        defaults={
            'hotel_name': 'Grand Heritage Resort',
            'hotel_contact_number': '9871192979',
            'hotel_website': 'https://grandheritageresort.demo',
            'hotel_description': (
                'Grand Heritage Resort is a 4-star luxury wilderness retreat located at Choi, '
                'Jim Corbett, Uttarakhand. Set amidst lush manicured gardens, the resort offers '
                '20 thoughtfully crafted rooms and suites (Cheetal Room, Sambar Room, Leopard Room, '
                'Tusker Room, and Tiger Suites), farm-to-table dining, wellness spa, swimming pool, '
                'and curated jungle safari experiences.'
            ),
            'hotel_floor_count': 5,
            'hotel_room_count': 20,
            'star_ratings_star_rating': 4,
            'check_in_time': datetime.time(14, 0),
            'check_out_time': datetime.time(11, 0),
            'address_line1': 'Choi Village, Near Jim Corbett',
            'address_line2': 'Ramnagar, Nainital District',
            'city': 'Jim Corbett Choi',
            'state': 'Uttarakhand',
            'country': 'India',
            'zipcode': '244715',
            'timezone': 'Asia/Kolkata',
            'language': 'English',
            'hotel_chain': chain,
        },
    )
    hotel.hotel_amenities.set(prop_amenities)

    # 4. PropertyDetail (banner & logo)
    PropertyDetail.objects.update_or_create(
        hotel=hotel,
        defaults={
            'property_segment': '4-Star Luxury Resort',
            'property_legal_name': 'Grand Heritage Hospitality Pvt. Ltd.',
            'location_map_url': 'https://maps.google.com/?q=Choi+Jim+Corbett+Ramnagar+Uttarakhand',
            'latitude': '29.4060',
            'longitude': '79.1390',
            'location_code': 'COR-CHOI',
            'hotel_logo': 'pic/grand_heritage_banner.jpg',
            'banner_image': 'banner_pic/grand_heritage_banner.jpg',
        },
    )

    # 5. Hotel Services
    services = [
        ('Jim Corbett Jeep Safari', 'Guided morning or afternoon Canter/Gypsy safari in Jhirna/Dhela zones.', '5500'),
        ('Wellness Spa Therapy', '60-minute rejuvenating holistic massage and aromatherapy session.', '3200'),
        ('Private Bonfire & BBQ', 'Evening lawn bonfire setup with curated barbecue platter for families.', '2500'),
        ('Station / Airport Transfer', 'Private AC sedan/SUV pickup & drop from Ramnagar/Pantnagar.', '3500'),
    ]
    for s_name, s_desc, s_cost in services:
        HotelServices.objects.update_or_create(
            hotel=hotel,
            service_name=s_name,
            defaults={'service_description': s_desc, 'service_cost': s_cost},
        )

    # 6. Meal Plans
    meal_plans = []
    for disp, short, const, _ in MEAL_PLAN_SPECS:
        mp, _ = MealPlan.objects.update_or_create(
            hotel=hotel,
            short_display_name=short,
            defaults={'display_name': disp, 'constant_name': const},
        )
        meal_plans.append(mp)

    # 7. Taxes
    Taxes_Setup.objects.update_or_create(
        hotels=hotel,
        taxes_name='GST 18% (Luxury Room Slab)',
        defaults={'taxes': '18'},
    )
    Taxes_Setup.objects.update_or_create(
        hotels=hotel,
        taxes_name='GST 12% (Standard Slab)',
        defaults={'taxes': '12'},
    )

    # 8. Rate Mappings
    bar_rm, _ = RateMapping.objects.update_or_create(
        hotel=hotel,
        rate_plan_name='Best Available Rate',
        defaults={'default_status': False},
    )
    corp_rm, _ = RateMapping.objects.update_or_create(
        hotel=hotel,
        rate_plan_name='Corporate / Long Stay Rate',
        defaults={'default_status': True},
    )

    # 9. Room Types, Details, Inclusions, Terms, Room Numbers & Weekday Rate Plans
    all_rooms_map = {}
    for spec in ROOM_SPECS:
        rt, _ = RoomType.objects.update_or_create(
            hotel=hotel,
            room_type_name=spec['name'],
            defaults={
                'room_type_abbreviation': spec['abbr'],
                'room_cost': spec['cost'],
                'room_type_description': spec['desc'],
                'smoke_friendly': 'NO',
                'pet_friendly': 'NO',
                'room_image_url': spec['image'],
            },
        )
        rt.room_amenities.set(room_amenities)
        rt.meal_plan.set(meal_plans)
        all_rooms_map[spec['name']] = (rt, spec)

        RoomTypeDetail.objects.update_or_create(
            room_type=rt,
            defaults={
                'max_adults': spec['max_adults'],
                'max_children': spec['max_children'],
                'max_pax': spec['max_pax'],
                'default_number_of_child': 1,
                'total_number_of_guests': spec['max_pax'],
                'base_occupancy': spec['base_occ'],
                'ideal_occupancy': spec['base_occ'],
                'room_size': spec['room_size'],
                'sync_room_type_on_ota': 'YES',
                'exclude_from_revenue': 'NO',
                'exclude_from_occupancy': 'NO',
                'exclude_from_upgrade': 'NO',
            },
        )
        RoomTypeInclusion.objects.update_or_create(
            room_type=rt,
            defaults={'inclusions_details': spec['inclusions']},
        )
        RoomTypeTermsConditions.objects.update_or_create(
            room_type=rt,
            defaults={
                'terms_conditions_details': (
                    'Check-in: 2:00 PM | Check-out: 11:00 AM. Valid government photo ID required '
                    'at check-in. Free cancellation up to 7 days prior to arrival.'
                ),
            },
        )

        for num in spec['rooms']:
            RoomNumber.objects.update_or_create(
                hotels=hotel,
                room_number=num,
                defaults={'room_type': rt},
            )

        # Populate weekday RatePlans (Mon-Sun) for BAR & Corporate
        for rm, discount in [(bar_rm, 1.0), (corp_rm, 0.88)]:
            for _, short, _, meal_delta in MEAL_PLAN_SPECS:
                for day in WEEKDAYS:
                    weekend_mult = 1.15 if day in ('Friday', 'Saturday', 'Sunday') else 1.0
                    double_rate = int(round((spec['cost'] + meal_delta) * weekend_mult * discount / 50.0) * 50)
                    single_rate = int(round(double_rate * 0.85 / 50.0) * 50)
                    RatePlan.objects.update_or_create(
                        hotel=hotel,
                        rate_mapping=rm,
                        room_type_id=rt,
                        meal_plan_name=short,
                        weekday=day,
                        defaults={
                            'single': single_rate,
                            'double': double_rate,
                            'extra_person': 2500,
                            'extra_child': 1500,
                            'room_type_name': spec['name'],
                        },
                    )

    # 10. Seed 50% inventory holds for ALL 12 months of 2027 (workaround: 10 of 20 rooms booked)
    # Remove any previous demo holds for this hotel to stay idempotent
    demo_hold_prefix = 'demo.hold.'
    Booking.objects.filter(hotel_id=hotel, booking_email__startswith=demo_hold_prefix).delete()
    Guest.objects.filter(hotel_id=hotel, guest_email_address__startswith=demo_hold_prefix).delete()

    hold_count = 0
    for month in range(1, 13):
        last_day = calendar.monthrange(2027, month)[1]
        ci = datetime.date(2027, month, 1)
        co = datetime.date(2027, month, last_day)
        # Ensure last day check-out extends to 1st of next month so the 31st/30th stays held
        if month < 12:
            co = datetime.date(2027, month + 1, 1)
        else:
            co = datetime.date(2028, 1, 1)

        nights = (co - ci).days
        guest_email = f"{demo_hold_prefix}2027{month:02d}@grandheritage.local"
        hold_guest, _ = Guest.objects.get_or_create(
            hotel_id=hotel,
            guest_email_address=guest_email,
            defaults={
                'guest_first_name': 'Demo Hold',
                'guest_last_name': calendar.month_abbr[month] + ' 2027',
                'guest_contact_number': '9871192979',
                'guest_special_requests': 'Synthetic 50% inventory allocation block for PMS demo',
                'guest_booking_date': ci,
                'guest_checkout_date': co,
            },
        )

        for spec in ROOM_SPECS:
            for rnum in spec['hold_rooms']:
                taxable = spec['cost'] * nights
                tax = int(round(taxable * 0.18))
                Booking.objects.create(
                    booking_date=datetime.date(2026, 12, 31),
                    duration_of_stay=str(nights),
                    check_in_date=ci,
                    check_out_date=co,
                    booking_payment_type='Demo Allocation Hold',
                    total_rooms_booked='1',
                    hotel_id=hotel,
                    taxable_amount=str(taxable),
                    total_tax=str(tax),
                    total_amount=str(taxable + tax),
                    adults='2',
                    children='0',
                    infants='0',
                    check_in_time=datetime.time(14, 0),
                    check_out_time=datetime.time(11, 0),
                    room_number=str(rnum),
                    guests=hold_guest,
                    property_name=hotel.hotel_name,
                    room_categories=spec['name'],
                    meal_plan='CP',
                    booking_email=guest_email,
                )
                hold_count += 1

    # 11. Sample realistic guests + confirmed/pending payments for Dashboard & Invoices demo
    OrderDetail.objects.filter(hotel_id=hotel, stripe_payment_intent__startswith='demo_pi_').delete()
    Booking.objects.filter(hotel_id=hotel, booking_email__endswith='@example.com').delete()
    Guest.objects.filter(hotel_id=hotel, guest_email_address__endswith='@example.com').delete()

    sample_stays = [
        (0, 101, 'Cheetal Room', 7500, datetime.date(2027, 1, 7), 2, True),
        (1, 201, 'Sambar Room', 8800, datetime.date(2027, 1, 12), 3, True),
        (2, 301, 'Leopard Room', 10500, datetime.date(2027, 1, 18), 2, True),
        (3, 401, 'Tusker Room', 12500, datetime.date(2027, 1, 22), 2, False),
        (4, 501, 'Tiger Suites', 16500, datetime.date(2027, 2, 5), 3, True),
        (5, 102, 'Cheetal Room', 7500, datetime.date(2027, 2, 14), 2, False),
    ]
    for idx, rnum, rname, rate, ci, nights, paid in sample_stays:
        fn, ln, phone, email = DEMO_GUESTS[idx]
        co = ci + datetime.timedelta(days=nights)
        taxable = (rate + 800) * nights
        tax = int(round(taxable * 0.18))
        total = taxable + tax
        g = Guest.objects.create(
            hotel_id=hotel,
            guest_first_name=fn,
            guest_last_name=ln,
            guest_contact_number=phone,
            guest_email_address=email,
            guest_special_requests='Early check-in requested if available' if idx % 2 == 0 else 'Safari inquiry',
            guest_booking_date=ci,
            guest_checkout_date=co,
        )
        OrderDetail.objects.create(
            customer_email=email,
            amount=total,
            stripe_payment_intent=f'demo_pi_{idx + 1}_{rnum}',
            has_paid=paid,
            total_room='1',
            guests=g,
            hotel_id=hotel,
        )
        Booking.objects.create(
            booking_date=datetime.date(2026, 12, 31),
            duration_of_stay=str(nights),
            check_in_date=ci,
            check_out_date=co,
            booking_payment_type='Booking Engine',
            total_rooms_booked='1',
            hotel_id=hotel,
            taxable_amount=str(taxable),
            total_tax=str(tax),
            total_amount=str(total),
            adults='2',
            children='0',
            infants='0',
            check_in_time=datetime.time(14, 0),
            check_out_time=datetime.time(11, 0),
            room_number=str(rnum),
            guests=g,
            property_name=hotel.hotel_name,
            room_categories=rname,
            meal_plan='CP',
            booking_email=email,
        )

    print(
        f"[seed_demo] Done! Chain={chain.id} Hotel={hotel.id} ({hotel.hotel_name}) "
        f"RoomTypes={RoomType.objects.filter(hotel=hotel).count()} "
        f"Rooms={RoomNumber.objects.filter(hotels=hotel).count()} "
        f"RatePlans={RatePlan.objects.filter(hotel=hotel).count()} "
        f"DemoHoldBookings={hold_count} (50% inventory held Jan-Dec 2027)"
    )


if __name__ == '__main__':
    seed()
