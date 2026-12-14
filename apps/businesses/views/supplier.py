from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.businesses.forms import AddressForm, SupplierForm
from apps.businesses.models import Supplier


class SupplierView(LoginRequiredMixin, ListView):
    model = Supplier
    template_name = "businesses/supplier.html"
    context_object_name = "suppliers"

    def get_queryset(self):
        return Supplier.objects.filter(user=self.request.user).select_related("address")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = SupplierForm()
        context["address_form"] = AddressForm()
        for supplier in context["suppliers"]:
            supplier.edit_form = SupplierForm(instance=supplier)
            supplier.edit_address_form = AddressForm(instance=supplier.address)
        return context
