from django.contrib import admin

from apps.businesses.models import (
    BusinessBankPaymentMethod,
    BusinessBankTransferPaymentMethod,
    BusinessEmailPaymentMethod,
    BusinessMobilePaymentMethod,
    BusinessURLPaymentMethod,
    PaymentMethod,
)


@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "recommended")
    list_filter = ("type", "recommended")
    search_fields = ("name",)


@admin.register(BusinessBankPaymentMethod)
class BusinessBankPaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("public_id", "business", "account_name", "account_number")
    list_filter = ("business",)
    search_fields = ("public_id", "account_name", "account_number")
    readonly_fields = ("public_id",)


@admin.register(BusinessEmailPaymentMethod)
class BusinessEmailPaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("public_id", "business", "email")
    list_filter = ("business",)
    search_fields = ("public_id", "email")
    readonly_fields = ("public_id",)


@admin.register(BusinessMobilePaymentMethod)
class BusinessMobilePaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("public_id", "business", "account_name", "mobile_number")
    list_filter = ("business",)
    search_fields = ("public_id", "account_name", "mobile_number")
    readonly_fields = ("public_id",)


@admin.register(BusinessURLPaymentMethod)
class BusinessURLPaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("public_id", "business", "url")
    list_filter = ("business",)
    search_fields = ("public_id", "url")
    readonly_fields = ("public_id",)


@admin.register(BusinessBankTransferPaymentMethod)
class BusinessBankTransferPaymentMethodAdmin(admin.ModelAdmin):
    list_display = ("public_id", "business", "bank_name", "account_name")
    list_filter = ("business",)
    search_fields = ("public_id", "bank_name", "account_name", "account_number", "swift_code")
    readonly_fields = ("public_id",)
