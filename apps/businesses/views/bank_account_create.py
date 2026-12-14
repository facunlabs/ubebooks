from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import BankAccountForm
from apps.businesses.models import BankAccount


class BankAccountCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = BankAccount
    form_class = BankAccountForm
    template_name = "businesses/bank_account_create.html"
    success_url = reverse_lazy("bank_account")
    success_message = "Bank account created successfully"

    def form_valid(self, form):
        super().form_valid(form)
        return HttpResponseClientRedirect(str(self.success_url))

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs
