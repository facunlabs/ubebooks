from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import AddressForm, BusinessForm
from apps.businesses.models import Business


class BusinessEditView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Business
    form_class = BusinessForm
    template_name = "businesses/business_edit.html"
    success_url = reverse_lazy("business")
    success_message = "Business updated successfully"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["business"] = self.object
        if self.request.POST:
            context["address_form"] = AddressForm(self.request.POST, instance=self.object.address)
        else:
            context["address_form"] = AddressForm(instance=self.object.address)
        return context

    def get_object(self, queryset=None):
        return get_object_or_404(Business, user=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        address_form = AddressForm(self.request.POST, instance=self.object.address)
        if address_form.is_valid():
            with transaction.atomic():
                self.object.address = address_form.save()
                super().form_valid(form)
            return HttpResponseClientRedirect(str(self.success_url))
        return self.render_to_response(self.get_context_data(form=form, address_form=address_form))
