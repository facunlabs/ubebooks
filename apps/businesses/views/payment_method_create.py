from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import (
    BusinessBankPaymentMethodForm,
    BusinessBankTransferPaymentMethodForm,
    BusinessEmailPaymentMethodForm,
    BusinessMobilePaymentMethodForm,
    BusinessURLPaymentMethodForm,
)
from apps.businesses.models import Business, PaymentMethod
from apps.businesses.utils.mappings import PAYMENT_METHOD_TYPE_MAPPING


class PaymentMethodCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    template_name = "businesses/business_detail_add_payment_method.html"
    success_message = "Payment method added successfully"

    def dispatch(self, request, *args, **kwargs):
        self.business = get_object_or_404(Business, user=request.user)
        payment_method_id = request.POST.get("payment_method")
        if not payment_method_id:
            raise Http404("Payment method not specified")
        try:
            payment_method = PaymentMethod.objects.get(id=payment_method_id)
        except PaymentMethod.DoesNotExist:
            raise Http404("Payment method not found")
        if payment_method.type not in PAYMENT_METHOD_TYPE_MAPPING:
            raise Http404("Invalid payment method type")
        self.model, self.form_class = PAYMENT_METHOD_TYPE_MAPPING[payment_method.type]  # ty: ignore[invalid-argument-type]
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["business"] = self.business
        context["bank_payment_method_form"] = BusinessBankPaymentMethodForm(business=self.business)
        context["email_payment_method_form"] = BusinessEmailPaymentMethodForm(business=self.business)
        context["mobile_payment_method_form"] = BusinessMobilePaymentMethodForm(business=self.business)
        context["url_payment_method_form"] = BusinessURLPaymentMethodForm(business=self.business)
        context["bank_transfer_payment_method_form"] = BusinessBankTransferPaymentMethodForm(business=self.business)
        recommended = PaymentMethod.objects.filter(recommended=True).order_by("name")
        not_recommended = PaymentMethod.objects.filter(recommended=False).order_by("name")
        context["payment_methods"] = list(recommended) + list(not_recommended)
        return context

    def form_valid(self, form):
        form.instance.business = self.business
        super().form_valid(form)
        return HttpResponseClientRedirect(self.get_success_url())

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["business"] = self.business
        return kwargs

    def get_success_url(self):
        return reverse_lazy("business")
