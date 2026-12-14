from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.http import Http404
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.utils.mappings import PAYMENT_METHOD_TYPE_MAPPING


class PaymentMethodEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    template_name = "businesses/business_detail_edit_payment_method.html"
    success_message = "Payment method updated successfully"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_object(self, queryset=None):
        public_id = self.kwargs.get("public_id")
        for model, form_class in PAYMENT_METHOD_TYPE_MAPPING.values():
            try:
                obj = model.objects.get(public_id=public_id, business__user=self.request.user)
                self.model = model
                self.form_class = form_class
                return obj
            except model.DoesNotExist:
                continue
        raise Http404("Payment method not found")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["pm"] = self.object
        return context

    def form_valid(self, form):
        super().form_valid(form)
        return HttpResponseClientRedirect(self.get_success_url())

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["business"] = self.object.business
        return kwargs

    def get_success_url(self):
        return reverse_lazy("business")
