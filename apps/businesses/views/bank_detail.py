from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView

from apps.businesses.models import Bank


class BankDetailView(LoginRequiredMixin, DetailView):
    model = Bank
    template_name = "businesses/bank_detail.html"
    context_object_name = "bank"
    slug_field = "public_id"
    slug_url_kwarg = "public_id"

    def get_queryset(self):
        return Bank.objects.filter(user=self.request.user)
