import pytest
from django.test import RequestFactory
from faker import Faker


@pytest.fixture(autouse=True)
def media_storage(settings, tmpdir):
    settings.MEDIA_ROOT = tmpdir.strpath


@pytest.fixture
def request_factory() -> RequestFactory:
    """Create a RequestFactory for testing."""
    return RequestFactory()


@pytest.fixture
def faker() -> Faker:
    """Creates a Faker instance for generating test data."""
    return Faker()
