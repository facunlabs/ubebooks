import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views.generic import View

from apps.businesses.models import Customer, Income


class IncomeImportView(LoginRequiredMixin, View):
    """
    Imports past income from a CSV without a header row:
    date (MM-DD-YYYY), customer public ID, description, reference, amount.

    Rows identical to existing income are skipped, so a file can be re-uploaded after fixing errors.
    """

    def post(self, request):
        redirect = HttpResponseRedirect(reverse("income"))

        csv_file = request.FILES.get("csv_file")
        if not csv_file:
            messages.error(request, "No CSV file provided")
            return redirect
        if not csv_file.name.endswith(".csv"):
            messages.error(request, "File must be a CSV")
            return redirect

        try:
            rows = list(csv.reader(csv_file.read().decode("utf-8-sig").splitlines()))
        except UnicodeDecodeError:
            messages.error(request, "Could not read the file. Save it as a UTF-8 CSV and try again.")
            return redirect

        customers = {c.public_id: c for c in Customer.objects.filter(user=request.user)}
        imported_count = 0
        skipped_count = 0
        for line, row in enumerate(rows, start=1):
            if not any(cell.strip() for cell in row):
                continue
            if len(row) != 5:
                messages.error(request, f"Line {line}: expected 5 columns, found {len(row)}.")
                continue

            date_str, customer_id, description, reference, amount_str = (cell.strip() for cell in row)
            try:
                date = datetime.strptime(date_str, "%m-%d-%Y").date()
            except ValueError:
                messages.error(request, f"Line {line}: date {date_str!r} isn't MM-DD-YYYY.")
                continue
            customer = customers.get(customer_id)
            if customer is None:
                messages.error(request, f"Line {line}: customer {customer_id!r} not found.")
                continue
            if not description:
                messages.error(request, f"Line {line}: description is required.")
                continue
            try:
                amount = Decimal(amount_str)
            except InvalidOperation:
                messages.error(request, f"Line {line}: amount {amount_str!r} isn't a number.")
                continue
            if amount <= 0:
                messages.error(request, f"Line {line}: amount must be positive.")
                continue

            _, created = Income.objects.get_or_create(
                user=request.user,
                date=date,
                customer=customer,
                description=description,
                reference=reference,
                amount=amount,
                invoice=None,
            )
            if created:
                imported_count += 1
            else:
                skipped_count += 1

        if imported_count:
            success_msg = f"Imported {imported_count} income record(s)"
            if skipped_count:
                success_msg += f", skipped {skipped_count} already imported"
            messages.success(request, success_msg)
        elif skipped_count:
            messages.info(request, f"Skipped {skipped_count} already imported, no new income imported")
        else:
            messages.warning(request, "No income was imported")

        return redirect
