from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db import transaction
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django_htmx.http import HttpResponseClientRedirect

from apps.businesses.forms import AddressForm, BusinessForm
from apps.businesses.models import Business


class BusinessCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Business
    form_class = BusinessForm
    template_name = "businesses/business_create.html"
    success_url = reverse_lazy("business")
    success_message = "Business created successfully"

    def dispatch(self, request, *args, **kwargs):
        # One business per user: once it exists, send them to it instead.
        if request.user.is_authenticated and Business.objects.filter(user=request.user).exists():
            return redirect("business")
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["address_form"] = AddressForm(self.request.POST) if self.request.POST else AddressForm()
        return context

    def form_valid(self, form):
        address_form = AddressForm(self.request.POST)
        if address_form.is_valid():
            form.instance.user = self.request.user
            with transaction.atomic():
                address = address_form.save()
                form.instance.address = address
                super().form_valid(form)
            return HttpResponseClientRedirect(str(self.success_url))
        return self.render_to_response(self.get_context_data(form=form, address_form=address_form))

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs
