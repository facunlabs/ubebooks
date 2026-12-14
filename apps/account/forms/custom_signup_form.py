from allauth.account.forms import SignupForm

from .base_form import BaseAllauthForm


class CustomSignupForm(BaseAllauthForm, SignupForm):
    pass
