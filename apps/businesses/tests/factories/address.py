from factory import Faker
from factory.django import DjangoModelFactory

from apps.businesses.models import Address


class AddressFactory(DjangoModelFactory):
    class Meta:
        model = Address

    street_address = Faker("street_address")
    postal_code = Faker("postcode")
    city = Faker("city")
    state_or_province = Faker("state")
    country = "Philippines"
