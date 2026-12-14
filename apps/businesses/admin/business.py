from django.contrib import admin

from apps.businesses.models import Business


@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ("public_id", "name", "personal_name", "tin", "branch_code", "is_vat_registered", "user")
    readonly_fields = ("public_id", "created_at", "updated_at")
    search_fields = ("public_id", "name", "personal_name", "tin")
    list_filter = ("user", "is_vat_registered", "created_at", "updated_at")

    def get_readonly_fields(self, request, obj=None):
        # Owner is fixed once created (BIR CBA 10g: record stamped with creating user).
        return (*self.readonly_fields, "user") if obj else self.readonly_fields
