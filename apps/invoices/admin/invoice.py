from django.contrib import admin
from django.contrib.admin import TabularInline

from apps.invoices.models import Invoice, InvoiceItem


class InvoiceItemInline(TabularInline):
    model = InvoiceItem
    extra = 1
    readonly_fields = ("public_id",)


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("public_id", "number", "date", "customer", "total_amount_due", "status", "user")
    readonly_fields = ("public_id", "created_at", "updated_at", "number")
    search_fields = ("public_id", "number", "customer__business_name")
    list_filter = ("status", "user", "date", "created_at")
    inlines = [InvoiceItemInline]

    def get_readonly_fields(self, request, obj=None):
        # Owner is fixed once created (BIR CBA 10g: record stamped with creating user).
        return (*self.readonly_fields, "user") if obj else self.readonly_fields
