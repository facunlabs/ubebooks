from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.businesses.forms import BankAccountForm
from apps.businesses.models import BankAccount


class BankAccountView(LoginRequiredMixin, ListView):
    model = BankAccount
    template_name = "businesses/bank_account.html"
    context_object_name = "bank_accounts"

    def get_queryset(self):
        return BankAccount.objects.filter(bank__user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = BankAccountForm(user=self.request.user)
        for bank_account in context["bank_accounts"]:
            bank_account.edit_form = BankAccountForm(instance=bank_account, user=self.request.user)
        return context
