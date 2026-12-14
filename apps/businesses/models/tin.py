from django.core.validators import RegexValidator
from django.db import models

tin_validator = RegexValidator(r"^\d{9}$", "TIN must be 9 digits.")
branch_code_validator = RegexValidator(r"^\d{4,5}$", "Branch code must be 4 or 5 digits.")


class TINMixin(models.Model):
    """BIR Taxpayer Identification Number: 9 digits + branch code, stored without dashes."""

    tin = models.CharField(
        max_length=9,
        null=True,
        blank=True,
        validators=[tin_validator],
        verbose_name="Tax identification number (TIN)",
    )
    branch_code = models.CharField(
        max_length=5,
        default="00000",
        blank=True,
        validators=[branch_code_validator],
        verbose_name="Branch code",
    )

    class Meta:
        abstract = True

    @property
    def formatted_tin(self):
        """e.g. 123-456-789-00000"""
        if not self.tin:
            return ""
        return f"{self.tin[:3]}-{self.tin[3:6]}-{self.tin[6:]}-{self.branch_code}"
