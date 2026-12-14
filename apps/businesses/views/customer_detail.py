from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.businesses.forms import AddressForm, CustomerForm
from apps.businesses.models import Customer


class CustomerDetailView(LoginRequiredMixin, DetailView):
    model = Customer
    template_name = "businesses/customer_detail.html"
    context_object_name = "customer"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["invoices"] = self.object.invoices_bought.order_by("-number")
        self.object.edit_form = CustomerForm(instance=self.object)
        self.object.edit_address_form = AddressForm(instance=self.object.address)
        return context
