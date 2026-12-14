from django import forms
from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class BaseForm(forms.Form):
    def __init__(self, *args, **kwargs):
        # Remove colon
        kwargs.setdefault("label_suffix", "")
        super().__init__(*args, **kwargs)


class BaseModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        # Remove colon
        kwargs.setdefault("label_suffix", "")
        super().__init__(*args, **kwargs)
