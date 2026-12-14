from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db import transaction
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import AddressForm, CustomerForm
from apps.businesses.models import Customer


class CustomerEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = "businesses/customer_edit.html"
    success_url = reverse_lazy("customer")
    success_message = "Customer updated successfully"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["customer"] = self.object
        if self.request.POST:
            context["address_form"] = AddressForm(self.request.POST, instance=self.object.address)
        else:
            context["address_form"] = AddressForm(instance=self.object.address)
        return context

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def form_valid(self, form):
        address_form = AddressForm(self.request.POST, instance=self.object.address)
        if address_form.is_valid():
            with transaction.atomic():
                self.object.address = address_form.save()
                super().form_valid(form)
            return HttpResponseClientRedirect(str(self.success_url))
        return self.render_to_response(self.get_context_data(form=form, address_form=address_form))
