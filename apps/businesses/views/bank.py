from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.businesses.forms import BankForm
from apps.businesses.models import Bank


class BankView(LoginRequiredMixin, ListView):
    model = Bank
    template_name = "businesses/bank.html"
    context_object_name = "banks"

    def get_queryset(self):
        return Bank.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = BankForm()
        for bank in context["banks"]:
            bank.edit_form = BankForm(instance=bank)
        return context
