import re

from django import forms


class TINFormMixin(forms.ModelForm):
    """Accepts TIN with or without dashes."""

    # Wider than the model field so dashed input reaches clean_tin; the model validates the result.
    tin = forms.CharField(
        max_length=20,
        required=False,
        label="Tax identification number (TIN)",
        widget=forms.TextInput(attrs={"class": "max-w-64", "inputmode": "numeric", "placeholder": "123-456-789"}),
    )

    def clean_tin(self):
        tin = re.sub(r"\D", "", self.cleaned_data.get("tin") or "")
        if len(tin) > 9:
            raise forms.ValidationError("Enter only the 9-digit TIN. Put the branch code in the Branch code field.")
        return tin or None

    def clean_branch_code(self):
        # Blank means head office.
        return self.cleaned_data.get("branch_code") or "00000"
