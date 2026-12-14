from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.utils.mappings import PAYMENT_METHOD_TYPE_MAPPING


class PaymentMethodDeleteView(LoginRequiredMixin, DeleteView):
    template_name = "businesses/business_detail_delete_payment_method.html"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_object(self, queryset=None):
        public_id = self.kwargs.get("public_id")
        for model, _ in PAYMENT_METHOD_TYPE_MAPPING.values():
            try:
                obj = model.objects.get(public_id=public_id, business__user=self.request.user)
                self.model = model
                return obj
            except model.DoesNotExist:
                continue
        raise Http404("Payment method not found")

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)
        messages.success(request, "Payment method deleted successfully")
        return HttpResponseClientRedirect(self.get_success_url())

    def get_success_url(self):
        return reverse_lazy("business")
