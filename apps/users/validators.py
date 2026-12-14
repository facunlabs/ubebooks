import re

from django.core.exceptions import ValidationError


class AlphanumericPasswordValidator:
    """BIR CBA requirement (RMC 5-2021 Annex B, 11f): passwords must combine letters and numbers."""

    def validate(self, password, user=None):
        if not (re.search(r"[A-Za-z]", password) and re.search(r"\d", password)):
            raise ValidationError(
                "Your password must contain at least one letter and one number.",
                code="password_not_alphanumeric",
            )

    def get_help_text(self):
        return "Your password must contain at least one letter and one number."
