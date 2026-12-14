from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import BankForm
from apps.businesses.models import Bank


class BankCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Bank
    form_class = BankForm
    template_name = "businesses/bank_create.html"
    success_url = reverse_lazy("bank")
    success_message = "Bank created successfully"

    def form_valid(self, form):
        form.instance.user = self.request.user
        super().form_valid(form)
        return HttpResponseClientRedirect(str(self.success_url))
