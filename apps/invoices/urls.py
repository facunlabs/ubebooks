from django.urls import path

from apps.invoices.views import (
    InvoiceCreateView,
    InvoiceDeleteView,
    InvoiceDetailView,
    InvoiceEditView,
    InvoiceIssueView,
    InvoiceItemListView,
    InvoiceMarkPaidView,
    InvoicePDFView,
    InvoicePreviewView,
    InvoiceView,
)

urlpatterns = [
    path("invoices/", InvoiceView.as_view(), name="invoice"),
    path("invoices/create/", InvoiceCreateView.as_view(), name="invoice_create"),
    path("invoices/preview/", InvoicePreviewView.as_view(), name="invoice_preview"),
    path("invoices/<slug:public_id>/", InvoiceDetailView.as_view(), name="invoice_detail"),
    path("invoices/<slug:public_id>/edit/", InvoiceEditView.as_view(), name="invoice_edit"),
    path("invoices/<slug:public_id>/delete/", InvoiceDeleteView.as_view(), name="invoice_delete"),
    path("invoices/<slug:public_id>/issue/", InvoiceIssueView.as_view(), name="invoice_issue"),
    path("invoices/<slug:public_id>/mark-paid/", InvoiceMarkPaidView.as_view(), name="invoice_mark_paid"),
    path("invoices/<slug:public_id>/pdf/", InvoicePDFView.as_view(), name="invoice_pdf"),
    path("invoices/<slug:public_id>/items/", InvoiceItemListView.as_view(), name="invoice_item_view"),
]
