from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import IncomeForm
from apps.businesses.models import Income


class IncomeEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Income
    form_class = IncomeForm
    template_name = "businesses/income_edit.html"
    success_url = reverse_lazy("income")
    success_message = "Income updated successfully"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        # Income from a paid invoice is read-only.
        return Income.objects.filter(user=self.request.user, invoice__isnull=True)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["income"] = self.object
        return context

    def form_valid(self, form):
        super().form_valid(form)
        return HttpResponseClientRedirect(str(self.success_url))
