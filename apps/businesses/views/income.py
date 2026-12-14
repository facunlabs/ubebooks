from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.businesses.forms import IncomeForm
from apps.businesses.models import Income


class IncomeView(LoginRequiredMixin, ListView):
    model = Income
    template_name = "businesses/income.html"
    context_object_name = "incomes"

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user).select_related("customer", "invoice")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = IncomeForm(user=self.request.user)
        for income in context["incomes"]:
            if not income.is_from_invoice:
                income.edit_form = IncomeForm(instance=income, user=self.request.user)
        return context
