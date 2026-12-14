from django.conf import settings
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
from django.utils import timezone

from apps.businesses.models.customer import Customer
from apps.core.base import BaseModel
from apps.core.helper import generate_public_id


def generate_invoice_id():
    return generate_public_id("inv_")


class Invoice(BaseModel):
    public_id = models.CharField(
        max_length=30,
        unique=True,
        default=generate_invoice_id,
        editable=False,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="invoices",
        verbose_name="User",
    )

    number = models.PositiveIntegerField(
        verbose_name="Invoice number",
    )
    date = models.DateField(
        default=timezone.now,
        verbose_name="Invoice date",
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="invoices_bought",
        verbose_name="Customer (billed to)",
    )
    total_amount_due = models.DecimalField(
        default=1,
        max_digits=10,
        decimal_places=2,
        verbose_name="Total amount due",
    )

    due_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Due date",
    )

    class Status(models.TextChoices):
        # draft -> pending (issued) -> paid; a draft can also be marked paid directly.
        DRAFT = ("draft", "Draft")
        PENDING = ("pending", "Pending")
        PAID = ("paid", "Paid")
        VOID = ("void", "Void")

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name="Status",
    )
    paid_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Paid at",
    )

    pdf = models.FileField(
        upload_to="invoices/",
        null=True,
        blank=True,
        verbose_name="Invoice PDF",
    )

    class PdfStatus(models.TextChoices):
        PENDING = ("pending", "Pending")
        GENERATING = ("generating", "Generating")
        READY = ("ready", "Ready")
        FAILED = ("failed", "Failed")

    pdf_status = models.CharField(
        max_length=20,
        choices=PdfStatus.choices,
        default=PdfStatus.PENDING,
        verbose_name="PDF status",
    )

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "number"], name="unique_invoice_number_per_user")]

    def update_total_amount_due(self):
        total = sum(item.amount for item in self.items.all())  # ty: ignore[missing-attribute]
        self.total_amount_due = total
        self.save(skip_pdf_generation=True)

    def save(self, *args, **kwargs):
        skip_pdf_generation = kwargs.pop("skip_pdf_generation", False)

        super().save(*args, **kwargs)

        if not skip_pdf_generation:
            from apps.invoices.tasks import save_pdf

            save_pdf.delay(self.id)

    @property
    def is_draft(self):
        return self.status == self.Status.DRAFT

    @property
    def is_paid(self):
        # Paid invoices are final: their income is in the books.
        return self.status == self.Status.PAID

    @property
    def can_mark_paid(self):
        return self.status in (self.Status.DRAFT, self.Status.PENDING)

    @property
    def invoice_number_display(self):
        return f"{self.number:04d}"

    def __str__(self):
        return f"Invoice number {self.number}"


@receiver(post_delete, sender=Invoice)
def delete_invoice_pdf(sender, instance, **kwargs):
    if instance.pdf and instance.pdf.name:
        instance.pdf.storage.delete(instance.pdf.name)
