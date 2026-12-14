from apps.businesses.models import Bank
from apps.core.base import BaseModelForm


class BankForm(BaseModelForm):
    class Meta:
        model = Bank
        fields = ["name", "country", "currency", "swift_code"]
