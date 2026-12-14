from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.businesses.forms import AddressForm, CustomerForm
from apps.businesses.models import Customer


class CustomerView(LoginRequiredMixin, ListView):
    model = Customer
    template_name = "businesses/customer.html"
    context_object_name = "customers"

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CustomerForm()
        context["address_form"] = AddressForm()
        for customer in context["customers"]:
            customer.edit_form = CustomerForm(instance=customer)
            customer.edit_address_form = AddressForm(instance=customer.address)
        return context
