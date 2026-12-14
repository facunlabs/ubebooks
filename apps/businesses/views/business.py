from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from apps.businesses.forms import AddressForm, BusinessForm
from apps.businesses.models import Business, PaymentMethod
from apps.businesses.utils.mappings import PAYMENT_METHOD_TYPE_MAPPING


class BusinessView(LoginRequiredMixin, TemplateView):
    """The user's business (one per user), or a setup prompt if it doesn't exist yet."""

    def get_template_names(self):
        if self.business is None:
            return ["businesses/business.html"]
        return ["businesses/business_detail.html"]

    def get(self, request, *args, **kwargs):
        self.business = Business.objects.filter(user=request.user).select_related("address").first()
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.business is None:
            context["form"] = BusinessForm(user=self.request.user)
            context["address_form"] = AddressForm()
            return context

        business = self.business
        business.edit_form = BusinessForm(instance=business, user=self.request.user)  # ty: ignore[missing-attribute]
        business.edit_address_form = AddressForm(instance=business.address)  # ty: ignore[missing-attribute]
        context["business"] = business

        recommended = PaymentMethod.objects.filter(recommended=True).order_by("name")
        not_recommended = PaymentMethod.objects.filter(recommended=False).order_by("name")
        context["payment_methods"] = list(recommended) + list(not_recommended)

        all_payment_methods = []
        for model, form_class in PAYMENT_METHOD_TYPE_MAPPING.values():
            pms = model.objects.filter(business=business)
            for pm in pms:
                pm.edit_form = form_class(instance=pm, business=business)  # ty: ignore[invalid-assignment]
            all_payment_methods.extend(pms)
        context["business_payment_methods"] = all_payment_methods

        form_context_mapping = {
            "bank": "bank_payment_method_form",
            "email": "email_payment_method_form",
            "mobile": "mobile_payment_method_form",
            "url": "url_payment_method_form",
            "bank_transfer": "bank_transfer_payment_method_form",
        }
        for payment_type, (_, form_class) in PAYMENT_METHOD_TYPE_MAPPING.items():
            context_key = form_context_mapping.get(payment_type)
            if context_key:
                context[context_key] = form_class(business=business)

        return context
