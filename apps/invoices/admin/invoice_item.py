from django.contrib import admin

from apps.invoices.models import InvoiceItem


@admin.register(InvoiceItem)
class InvoiceItemAdmin(admin.ModelAdmin):
    pass
