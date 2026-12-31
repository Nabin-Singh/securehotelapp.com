"""
Idempotent seeder for the master Ima CRM PartnerAPIClient (`access_all_hotels=True`).

Reads IMA_CRM_API_KEY and IMA_CRM_API_SECRET from environment variables.
Never prints the plaintext secret to logs.
"""
import os
import sys

sys.path.insert(0, '/app/ImaHotel')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ImaHotel.docker_settings')

import django
django.setup()

from ai_agent.models import DEFAULT_SCOPES, PartnerAPIClient


def main():
    api_key = os.getenv('IMA_CRM_API_KEY', '').strip()
    api_secret = os.getenv('IMA_CRM_API_SECRET', '').strip()
    if not api_key or not api_secret:
        print('[seed_partner_clients] IMA_CRM_API_KEY / IMA_CRM_API_SECRET not set; skipping.')
        return

    client, created = PartnerAPIClient.objects.get_or_create(
        api_key=api_key,
        defaults={
            'name': 'Ima CRM Production',
            'access_all_hotels': True,
            'scopes': DEFAULT_SCOPES,
            'is_active': True,
        },
    )
    client.name = 'Ima CRM Production'
    client.access_all_hotels = True
    client.scopes = DEFAULT_SCOPES
    client.is_active = True
    client.set_secret(api_secret)
    client.save()
    action = 'Created' if created else 'Updated'
    print(f'[seed_partner_clients] {action} {client.name} (api_key={client.api_key}, access_all_hotels=True)')


if __name__ == '__main__':
    main()
