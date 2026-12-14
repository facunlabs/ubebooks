from django.core.files.storage import storages


def public_storage():
    """Storage for files anyone may view (e.g. blog images), unlike the private default storage."""
    return storages["public"]
