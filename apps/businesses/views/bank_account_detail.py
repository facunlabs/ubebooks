from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.businesses.models import BankAccount


class BankAccountDetailView(LoginRequiredMixin, DetailView):
    model = BankAccount
    template_name = "businesses/bank_account_detail.html"
    context_object_name = "bank_account"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return BankAccount.objects.filter(bank__user=self.request.user)
