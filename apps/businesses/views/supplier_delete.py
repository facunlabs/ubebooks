from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import ProtectedError
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Supplier


class SupplierDeleteView(LoginRequiredMixin, DeleteView):
    model = Supplier
    template_name = "businesses/supplier_delete.html"
    success_url = reverse_lazy("supplier")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Supplier.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        try:
            super().delete(request, *args, **kwargs)
        except ProtectedError:
            # Expenses keep their supplier for the books (Cash Disbursements Journal).
            messages.error(request, "This supplier has expenses, so it can't be deleted.")
        else:
            messages.success(request, "Supplier deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
