from django.contrib import admin

from apps.businesses.models import Income


@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = (
        "public_id",
        "date",
        "description",
        "customer",
        "reference",
        "amount",
        "invoice",
        "user",
    )
    readonly_fields = (
        "public_id",
        "invoice",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "public_id",
        "description",
        "reference",
        "customer__business_name",
    )
    list_filter = (
        "user",
        "date",
    )
    list_select_related = (
        "customer",
        "invoice",
        "user",
    )

    def get_readonly_fields(self, request, obj=None):
        return (*self.readonly_fields, "user") if obj else self.readonly_fields
