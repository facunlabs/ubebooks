from decimal import Decimal

from django.utils import timezone
from factory import Faker, LazyFunction, SelfAttribute, SubFactory
from factory.django import DjangoModelFactory

from apps.businesses.models import Income
from apps.users.tests.factories import UserFactory

from .customer import CustomerFactory


class IncomeFactory(DjangoModelFactory):
    class Meta:
        model = Income

    user = SubFactory(UserFactory)
    customer = SubFactory(CustomerFactory, user=SelfAttribute("..user"))
    date = LazyFunction(timezone.localdate)
    description = Faker("sentence", nb_words=3)
    amount = Decimal("1000.00")
