from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('hotelchain', '0002_hotelchain_user'),
    ]

    operations = [
        migrations.AddField(
            model_name='hotelchain',
            name='staff_users',
            field=models.ManyToManyField(
                blank=True,
                help_text='Additional staff accounts (manager, front desk, reservations, accounts) allowed to view this chain and its hotels.',
                related_name='staff_hotel_chains',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
