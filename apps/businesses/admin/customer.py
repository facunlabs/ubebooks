from django.contrib import admin

from apps.businesses.models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("public_id", "business_name", "personal_name", "email", "tin", "branch_code", "user")
    readonly_fields = ("public_id", "created_at", "updated_at")
    search_fields = ("public_id", "business_name", "personal_name", "email", "tin")
    list_filter = ("user", "created_at", "updated_at")

    def get_readonly_fields(self, request, obj=None):
        # Owner is fixed once created (BIR CBA 10g: record stamped with creating user).
        return (*self.readonly_fields, "user") if obj else self.readonly_fields
