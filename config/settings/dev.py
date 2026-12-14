from .base import *

DEBUG = True

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# Use uncached loaders so template changes reflect without server restart
TEMPLATES[0]["OPTIONS"]["loaders"] = [  # ty: ignore[invalid-assignment]
    "django.template.loaders.filesystem.Loader",
    "django.template.loaders.app_directories.Loader",
    "django_components.template_loader.Loader",
]

COMPONENTS = ComponentsSettings(
    dirs=[BASE_DIR / "components"],
    reload_on_file_change=True,
)
