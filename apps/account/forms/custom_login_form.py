from allauth.account.forms import LoginForm

from .base_form import BaseAllauthForm


class CustomLoginForm(BaseAllauthForm, LoginForm):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.fields["password"].help_text = ""
