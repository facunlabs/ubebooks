from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import ExpenseForm
from apps.businesses.models import Expense


class ExpenseEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Expense
    form_class = ExpenseForm
    template_name = "businesses/expense_edit.html"
    success_url = reverse_lazy("expense")
    success_message = "Expense updated successfully"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["expense"] = self.object
        return context

    def form_valid(self, form):
        super().form_valid(form)
        return HttpResponseClientRedirect(str(self.success_url))
