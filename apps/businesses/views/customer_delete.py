from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import ProtectedError
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Customer


class CustomerDeleteView(LoginRequiredMixin, DeleteView):
    model = Customer
    template_name = "businesses/customer_delete.html"
    success_url = reverse_lazy("customer")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        try:
            super().delete(request, *args, **kwargs)
        except ProtectedError:
            # Income keeps its customer for the books (Cash Receipts Journal).
            messages.error(request, "This customer has income, so it can't be deleted.")
        else:
            messages.success(request, "Customer deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
