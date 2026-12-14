from factory import Faker, SubFactory
from factory.django import DjangoModelFactory

from apps.businesses.models import Customer
from apps.users.tests.factories import UserFactory

from .address import AddressFactory


class CustomerFactory(DjangoModelFactory):
    class Meta:
        model = Customer

    user = SubFactory(UserFactory)
    business_name = Faker("company")
    email = Faker("company_email")
    address = SubFactory(AddressFactory)
