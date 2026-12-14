from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("invoices", "0003_remove_invoice_seller"),
    ]

    operations = [
        # New invoices start as draft (was pending). Existing rows are unchanged.
        migrations.AlterField(
            model_name="invoice",
            name="status",
            field=models.CharField(
                choices=[("draft", "Draft"), ("pending", "Pending"), ("paid", "Paid"), ("void", "Void")],
                default="draft",
                max_length=20,
                verbose_name="Status",
            ),
        ),
    ]
