from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import BankForm
from apps.businesses.models import Bank


class BankEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Bank
    form_class = BankForm
    template_name = "businesses/bank_edit.html"
    success_url = reverse_lazy("bank")
    success_message = "Bank updated successfully"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["bank"] = self.object
        return context

    def get_queryset(self):
        return Bank.objects.filter(user=self.request.user)

    def form_valid(self, form):
        super().form_valid(form)
        return HttpResponseClientRedirect(str(self.success_url))
