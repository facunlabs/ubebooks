from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Bank


class BankDeleteView(LoginRequiredMixin, DeleteView):
    model = Bank
    template_name = "businesses/bank_delete.html"
    success_url = reverse_lazy("bank")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Bank.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)
        messages.success(request, "Bank deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
