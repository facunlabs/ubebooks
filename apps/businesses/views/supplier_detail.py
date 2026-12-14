from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.businesses.forms import AddressForm, SupplierForm
from apps.businesses.models import Supplier


class SupplierDetailView(LoginRequiredMixin, DetailView):
    model = Supplier
    template_name = "businesses/supplier_detail.html"
    context_object_name = "supplier"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Supplier.objects.filter(user=self.request.user).select_related("address")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["expenses"] = self.object.expenses.all()
        self.object.edit_form = SupplierForm(instance=self.object)
        self.object.edit_address_form = AddressForm(instance=self.object.address)
        return context
