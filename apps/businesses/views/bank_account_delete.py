from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import BankAccount


class BankAccountDeleteView(LoginRequiredMixin, DeleteView):
    model = BankAccount
    template_name = "businesses/bank_account_delete.html"
    success_url = reverse_lazy("bank_account")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return BankAccount.objects.filter(bank__user=self.request.user)

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)
        messages.success(request, "Bank account deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
