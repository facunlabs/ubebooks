from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.models import Income


class IncomeDeleteView(LoginRequiredMixin, DeleteView):
    model = Income
    template_name = "businesses/income_delete.html"
    success_url = reverse_lazy("income")
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        # Income from a paid invoice is read-only.
        return Income.objects.filter(user=self.request.user, invoice__isnull=True)

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)
        messages.success(request, "Income deleted successfully")
        return HttpResponseClientRedirect(str(self.success_url))
