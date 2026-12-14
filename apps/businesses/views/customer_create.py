from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db import transaction
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import AddressForm, CustomerForm
from apps.businesses.models import Customer


class CustomerCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = "businesses/customer_create.html"
    success_url = reverse_lazy("customer")
    success_message = "Customer created successfully"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["address_form"] = AddressForm(self.request.POST) if self.request.POST else AddressForm()
        return context

    def form_valid(self, form):
        address_form = AddressForm(self.request.POST)
        if address_form.is_valid():
            form.instance.user = self.request.user
            with transaction.atomic():
                form.instance.address = address_form.save()
                super().form_valid(form)
            return HttpResponseClientRedirect(str(self.success_url))
        return self.render_to_response(self.get_context_data(form=form, address_form=address_form))
