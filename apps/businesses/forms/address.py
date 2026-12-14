from apps.businesses.models import Address
from apps.core.base import BaseModelForm


class AddressForm(BaseModelForm):
    class Meta:
        model = Address
        fields = ["street_address", "postal_code", "city", "state_or_province", "country"]
