from django.contrib import admin

from apps.businesses.models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        "public_id",
        "date",
        "description",
        "supplier",
        "reference",
        "amount",
        "user",
    )
    readonly_fields = (
        "public_id",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "public_id",
        "description",
        "reference",
        "supplier__name",
    )
    list_filter = (
        "user",
        "date",
    )
    list_select_related = (
        "supplier",
        "user",
    )

    def get_readonly_fields(self, request, obj=None):
        return (*self.readonly_fields, "user") if obj else self.readonly_fields
