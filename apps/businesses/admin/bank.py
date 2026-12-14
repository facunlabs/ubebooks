from django.contrib import admin

from apps.businesses.models import Bank


@admin.register(Bank)
class BankAdmin(admin.ModelAdmin):
    pass
