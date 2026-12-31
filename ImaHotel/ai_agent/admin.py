from django.contrib import admin, messages
from django.utils.html import format_html

from .models import PartnerAPIClient, generate_api_key, generate_api_secret


@admin.register(PartnerAPIClient)
class PartnerAPIClientAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'api_key',
        'access_all_hotels',
        'is_active',
        'scopes',
        'expires_at',
        'last_used_at',
        'created_at',
    )
    list_filter = ('access_all_hotels', 'is_active', 'created_at')
    search_fields = ('name', 'api_key')
    filter_horizontal = ('allowed_chains', 'allowed_hotels')
    readonly_fields = ('secret_status', 'last_used_at', 'created_at', 'updated_at')
    actions = ('rotate_secret', 'revoke_clients', 'activate_clients')

    fieldsets = (
        ('Client Identity', {
            'fields': ('name', 'api_key', 'secret_status', 'is_active', 'expires_at'),
        }),
        ('Multi-Tenant Access Scope', {
            'fields': ('access_all_hotels', 'allowed_chains', 'allowed_hotels', 'scopes'),
            'description': (
                'Enable "Access all hotels" ONLY for Ima CRM. '
                'For external companies, leave it unchecked and assign allowed chains/hotels.'
            ),
        }),
        ('Audit', {
            'fields': ('last_used_at', 'created_at', 'updated_at'),
        }),
    )

    @admin.display(description='API Secret')
    def secret_status(self, obj):
        if obj and obj.api_secret_hash:
            return 'Configured (hashed — use "Rotate API Secret" action to generate a new one)'
        return 'Will be generated automatically on save (shown once in banner)'

    def save_model(self, request, obj, form, change):
        raw_secret = None
        if not obj.api_key:
            obj.api_key = generate_api_key()
        if not obj.api_secret_hash:
            raw_secret = generate_api_secret()
            obj.set_secret(raw_secret)
        super().save_model(request, obj, form, change)
        if raw_secret:
            self.message_user(
                request,
                format_html(
                    '<strong>IMPORTANT — Copy now (shown ONCE):</strong><br>'
                    'Client: <code>{}</code><br>'
                    'X-API-Key: <code>{}</code><br>'
                    'X-API-Secret: <code>{}</code>',
                    obj.name, obj.api_key, raw_secret,
                ),
                level=messages.WARNING,
            )

    @admin.action(description='Rotate API Secret (generates new secret, shown once)')
    def rotate_secret(self, request, queryset):
        for client in queryset:
            raw_secret = generate_api_secret()
            client.set_secret(raw_secret)
            client.save(update_fields=['api_secret_hash', 'updated_at'])
            self.message_user(
                request,
                format_html(
                    '<strong>Rotated secret for {} (copy now, shown ONCE):</strong> '
                    'X-API-Key: <code>{}</code> | X-API-Secret: <code>{}</code>',
                    client.name, client.api_key, raw_secret,
                ),
                level=messages.WARNING,
            )

    @admin.action(description='Revoke selected API clients')
    def revoke_clients(self, request, queryset):
        count = queryset.update(is_active=False)
        self.message_user(request, f'Revoked {count} API client(s).', level=messages.SUCCESS)

    @admin.action(description='Activate selected API clients')
    def activate_clients(self, request, queryset):
        count = queryset.update(is_active=True)
        self.message_user(request, f'Activated {count} API client(s).', level=messages.SUCCESS)
