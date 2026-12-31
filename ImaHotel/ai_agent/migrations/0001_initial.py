from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('hotel', '0002_hotel_hotel_chain'),
        ('hotelchain', '0002_hotelchain_user'),
    ]

    operations = [
        migrations.CreateModel(
            name='PartnerAPIClient',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text='Company or integration name (e.g., Ima CRM Production)', max_length=120)),
                ('api_key', models.CharField(blank=True, db_index=True, help_text='Public key ID sent in X-API-Key header. Auto-generated if left blank.', max_length=100, unique=True)),
                ('api_secret_hash', models.CharField(blank=True, help_text='PBKDF2 hash of the secret (never stored in plaintext).', max_length=255)),
                ('access_all_hotels', models.BooleanField(default=False, help_text='Grant access to ALL hotels/resorts across all chains (enable ONLY for Ima CRM).')),
                ('scopes', models.CharField(default='read,quote,reserve,confirm_payment,cancel', help_text='Comma-separated permissions: read,quote,reserve,confirm_payment,cancel', max_length=255)),
                ('is_active', models.BooleanField(default=True, help_text='Uncheck to instantly revoke this key.')),
                ('expires_at', models.DateTimeField(blank=True, help_text='Optional expiry date/time.', null=True)),
                ('last_used_at', models.DateTimeField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('allowed_chains', models.ManyToManyField(blank=True, help_text='All hotels in these chains are accessible (ignored if access_all_hotels is True).', related_name='partner_api_clients', to='hotelchain.HotelChain')),
                ('allowed_hotels', models.ManyToManyField(blank=True, help_text='Specific hotels accessible to this client (ignored if access_all_hotels is True).', related_name='partner_api_clients', to='hotel.Hotel')),
            ],
            options={
                'verbose_name': 'Partner API Client',
                'verbose_name_plural': 'Partner API Clients',
                'db_table': 'partner_api_client',
                'ordering': ['-created_at'],
            },
        ),
    ]
