"""
Idempotent role-based user seeder for Ima PMS (ImaHotel + bookingEnginePms).

Reads SEED_USER_PASSWORD from the environment. Never hardcodes credentials.
Run inside the container:
  python /usr/local/bin/seed_users.py imahotel
  python /usr/local/bin/seed_users.py bookingenginepms
"""
import os
import sys

USERS = [
    {
        'username': 'superadmin',
        'email': 'superadmin@securehotelapp.com',
        'first_name': 'Super',
        'last_name': 'Admin',
        'phone_number': '9871192979',
        'age': 35,
        'gender': 'M',
        'group': 'Super Admin',
        'is_superuser': True,
        'is_staff': True,
    },
    {
        'username': 'owner',
        'email': 'owner@securehotelapp.com',
        'first_name': 'Hotel',
        'last_name': 'Owner',
        'phone_number': '9871192979',
        'age': 42,
        'gender': 'M',
        'group': 'Hotel Chain Owner',
        'is_superuser': False,
        'is_staff': True,
    },
    {
        'username': 'manager',
        'email': 'manager@securehotelapp.com',
        'first_name': 'Property',
        'last_name': 'Manager',
        'phone_number': '9871192979',
        'age': 34,
        'gender': 'F',
        'group': 'Property Manager',
        'is_superuser': False,
        'is_staff': True,
    },
    {
        'username': 'frontdesk',
        'email': 'frontdesk@securehotelapp.com',
        'first_name': 'Front',
        'last_name': 'Desk',
        'phone_number': '9871192979',
        'age': 26,
        'gender': 'F',
        'group': 'Front Desk / Receptionist',
        'is_superuser': False,
        'is_staff': False,
    },
    {
        'username': 'reservations',
        'email': 'reservations@securehotelapp.com',
        'first_name': 'Reservations',
        'last_name': 'Agent',
        'phone_number': '9871192979',
        'age': 28,
        'gender': 'M',
        'group': 'Reservations Agent',
        'is_superuser': False,
        'is_staff': False,
    },
    {
        'username': 'accounts',
        'email': 'accounts@securehotelapp.com',
        'first_name': 'Accounts',
        'last_name': 'Finance',
        'phone_number': '9871192979',
        'age': 31,
        'gender': 'F',
        'group': 'Accountant / Finance',
        'is_superuser': False,
        'is_staff': False,
    },
]


def seed_imahotel(password):
    sys.path.insert(0, '/app/ImaHotel')
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ImaHotel.docker_settings')
    import django
    django.setup()

    from django.contrib.auth.models import Group
    from allauth.account.models import EmailAddress
    from user.models import CustomUser, Profile

    for spec in USERS:
        group, _ = Group.objects.get_or_create(name=spec['group'])
        user, created = CustomUser.objects.get_or_create(
            email=spec['email'],
            defaults={
                'is_superuser': spec['is_superuser'],
                'is_staff': spec['is_staff'],
                'is_active': True,
            },
        )
        user.is_superuser = spec['is_superuser']
        user.is_staff = spec['is_staff']
        user.is_active = True
        user.set_password(password)
        user.save()
        user.groups.add(group)

        Profile.objects.update_or_create(
            user=user,
            defaults={
                'first_name': spec['first_name'],
                'last_name': spec['last_name'],
                'phone_number': spec['phone_number'],
                'age': spec['age'],
                'gender': spec['gender'],
            },
        )
        EmailAddress.objects.update_or_create(
            user=user,
            email=spec['email'],
            defaults={'verified': True, 'primary': True},
        )
        action = 'Created' if created else 'Updated'
        print(f"[seed_users][ImaHotel] {action} {spec['email']} ({spec['group']})")


def seed_bookingenginepms(password):
    sys.path.insert(0, '/app/bookingEnginePms')
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookingEnginePms.docker_settings')
    import django
    django.setup()

    from django.contrib.auth.models import Group, User

    for spec in USERS:
        group, _ = Group.objects.get_or_create(name=spec['group'])
        user, created = User.objects.get_or_create(
            username=spec['username'],
            defaults={
                'email': spec['email'],
                'first_name': spec['first_name'],
                'last_name': spec['last_name'],
                'is_superuser': spec['is_superuser'],
                'is_staff': spec['is_staff'],
                'is_active': True,
            },
        )
        user.email = spec['email']
        user.first_name = spec['first_name']
        user.last_name = spec['last_name']
        user.is_superuser = spec['is_superuser']
        user.is_staff = spec['is_staff']
        user.is_active = True
        user.set_password(password)
        user.save()
        user.groups.add(group)
        action = 'Created' if created else 'Updated'
        print(f"[seed_users][bookingEnginePms] {action} {spec['username']} ({spec['group']})")


if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else 'all'
    pwd = os.getenv('SEED_USER_PASSWORD', '').strip()
    if not pwd:
        print('[seed_users] SEED_USER_PASSWORD is empty; skipping user seeding.')
        sys.exit(0)
    if target in ('imahotel', 'all'):
        seed_imahotel(pwd)
    if target in ('bookingenginepms', 'all'):
        seed_bookingenginepms(pwd)
