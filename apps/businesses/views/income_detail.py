from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.businesses.forms import IncomeForm
from apps.businesses.models import Income


class IncomeDetailView(LoginRequiredMixin, DetailView):
    model = Income
    template_name = "businesses/income_detail.html"
    context_object_name = "income"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user).select_related("customer", "customer__address", "invoice")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if not self.object.is_from_invoice:
            self.object.edit_form = IncomeForm(instance=self.object, user=self.request.user)
        return context
