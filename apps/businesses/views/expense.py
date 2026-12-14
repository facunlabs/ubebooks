from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.businesses.forms import ExpenseForm
from apps.businesses.models import Expense


class ExpenseView(LoginRequiredMixin, ListView):
    model = Expense
    template_name = "businesses/expense.html"
    context_object_name = "expenses"

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user).select_related("supplier")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = ExpenseForm(user=self.request.user)
        for expense in context["expenses"]:
            expense.edit_form = ExpenseForm(instance=expense, user=self.request.user)
        return context
