from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.businesses.forms import ExpenseForm
from apps.businesses.models import Expense


class ExpenseDetailView(LoginRequiredMixin, DetailView):
    model = Expense
    template_name = "businesses/expense_detail.html"
    context_object_name = "expense"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user).select_related("supplier", "supplier__address")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        self.object.edit_form = ExpenseForm(instance=self.object, user=self.request.user)
        return context
