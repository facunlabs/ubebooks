from allauth.account.forms import ResetPasswordKeyForm

from .base_form import BaseAllauthForm


class CustomResetPasswordKeyForm(BaseAllauthForm, ResetPasswordKeyForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "New password"
        self.fields["password2"].label = "New password (again)"
        self.fields["password1"].widget.attrs.pop("placeholder", None)
        self.fields["password2"].widget.attrs.pop("placeholder", None)
