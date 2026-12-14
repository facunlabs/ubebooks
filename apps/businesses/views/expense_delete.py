from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Expense


class ExpenseDeleteView(LoginRequiredMixin, DeleteView):
    model = Expense
    template_name = "businesses/expense_delete.html"
    success_url = reverse_lazy("expense")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)
        messages.success(request, "Expense deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
