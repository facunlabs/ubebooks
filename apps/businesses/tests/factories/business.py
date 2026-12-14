from factory import Faker, SubFactory
from factory.django import DjangoModelFactory

from apps.businesses.models import Business
from apps.users.tests.factories import UserFactory

from .address import AddressFactory


class BusinessFactory(DjangoModelFactory):
    class Meta:
        model = Business
        django_get_or_create = ("user",)

    user = SubFactory(UserFactory)
    name = Faker("name")
    address = SubFactory(AddressFactory)
    tin = Faker("numerify", text="#########")
    branch_code = "00000"
    is_vat_registered = False
