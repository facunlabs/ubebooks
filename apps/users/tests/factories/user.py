from typing import Any

from allauth.account.models import EmailAddress
from factory import Sequence, post_generation
from factory.django import DjangoModelFactory
from faker import Faker

from apps.users.models import CustomUser

fake = Faker()


class UserFactory(DjangoModelFactory):
    class Meta:
        model = CustomUser
        django_get_or_create = ["email"]
        skip_postgeneration_save = True  # the password hook saves the instance itself

    # Random username with a sequence suffix guarantees uniqueness (email is unique on the user model).
    email = Sequence(lambda n: f"{fake.user_name()}_{n}@example.com")

    @post_generation
    def password(self: CustomUser, create: bool, extracted: str | None, **kwargs: Any) -> None:
        self.set_password(extracted or "password123")
        if create:
            self.save()

    @post_generation
    def verified_email(self: CustomUser, create: bool, extracted: bool | None, **kwargs: Any) -> None:
        """Verified allauth email address, so the user can log in (verification is mandatory)."""
        if create and extracted is not False:
            EmailAddress.objects.get_or_create(
                user=self, email=self.email, defaults={"verified": True, "primary": True}
            )
