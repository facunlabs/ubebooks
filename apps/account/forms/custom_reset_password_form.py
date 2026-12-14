from allauth.account.forms import ResetPasswordForm

from .base_form import BaseAllauthForm


class CustomResetPasswordForm(BaseAllauthForm, ResetPasswordForm):
    pass
