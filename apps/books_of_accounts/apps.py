from django.apps import AppConfig


class BooksOfAccountsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.books_of_accounts"

    def ready(self):
        import apps.books_of_accounts.signals
