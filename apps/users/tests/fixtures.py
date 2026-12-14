import pytest
from django.test import Client

from apps.users.models import CustomUser
from apps.users.tests.factories import UserFactory


@pytest.fixture
def user() -> CustomUser:
    """Basic user fixture."""
    return UserFactory.create()


@pytest.fixture
def other_user() -> CustomUser:
    """A second user, for checking one user can't see another's data."""
    return UserFactory.create()


@pytest.fixture
def user_client(user: CustomUser) -> Client:
    """Client logged in as `user`."""
    client = Client()
    client.force_login(user)
    return client
