from django.contrib import admin

from apps.businesses.models import Address


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    pass
