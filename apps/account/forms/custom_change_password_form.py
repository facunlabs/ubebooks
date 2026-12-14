from allauth.account.forms import ChangePasswordForm

from .base_form import BaseAllauthForm


class CustomChangePasswordForm(BaseAllauthForm, ChangePasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["oldpassword"].label = "Old password"
        self.fields["password1"].label = "New password"
        self.fields["password2"].label = "New password (again)"
        self.fields["oldpassword"].widget.attrs.pop("placeholder", None)
        self.fields["password1"].widget.attrs.pop("placeholder", None)
        self.fields["password2"].widget.attrs.pop("placeholder", None)
