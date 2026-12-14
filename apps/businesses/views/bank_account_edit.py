from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import BankAccountForm
from apps.businesses.models import BankAccount


class BankAccountEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = BankAccount
    form_class = BankAccountForm
    template_name = "businesses/bank_account_edit.html"
    success_url = reverse_lazy("bank_account")
    success_message = "Bank account updated successfully"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["bank_account"] = self.object
        return context

    def get_queryset(self):
        return BankAccount.objects.filter(bank__user=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        super().form_valid(form)
        return HttpResponseClientRedirect(str(self.success_url))
