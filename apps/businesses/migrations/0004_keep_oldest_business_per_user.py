from django.db import migrations


def keep_oldest_business_per_user(apps, schema_editor):
    """
    Prepare for Business.user becoming one-to-one (0005): keep each user's oldest business and
    delete the rest. Their invoices and payment methods are deleted with them (CASCADE).

    Kept separate from 0005 because Postgres refuses to ALTER a table in the same transaction
    that deleted rows referencing it ("pending trigger events").
    """
    Business = apps.get_model("businesses", "Business")

    kept_user_ids = set()
    for business in Business.objects.order_by("user_id", "created_at", "id"):
        if business.user_id in kept_user_ids:
            business.delete()
        else:
            kept_user_ids.add(business.user_id)


class Migration(migrations.Migration):
    dependencies = [
        ("businesses", "0003_business_branch_code_business_is_vat_registered_and_more"),
        # Invoice.seller lives here, so deleting a business also deletes its invoices.
        ("invoices", "0002_initial"),
    ]

    operations = [
        migrations.RunPython(keep_oldest_business_per_user, migrations.RunPython.noop),
    ]
