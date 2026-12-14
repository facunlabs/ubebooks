from django.urls import path

from apps.books_of_accounts.views import (
    CashDisbursementsJournalPdfView,
    CashDisbursementsJournalView,
    CashReceiptsJournalPdfView,
    CashReceiptsJournalView,
    Form1701AView,
    Form1701QView,
    HomeView,
    SettingsView,
)

urlpatterns = [
    path("home/", HomeView.as_view(), name="home"),
    path(
        "home/1701q/<int:year>/q<int:quarter>/",
        Form1701QView.as_view(),
        name="form_1701q",
    ),
    path("home/1701a/<int:year>/", Form1701AView.as_view(), name="form_1701a"),
    path("cash-receipts-journal/", CashReceiptsJournalView.as_view(), name="cash_receipts_journal"),
    path("cash-receipts-journal/pdf/", CashReceiptsJournalPdfView.as_view(), name="cash_receipts_journal_pdf"),
    path("cash-disbursements-journal/", CashDisbursementsJournalView.as_view(), name="cash_disbursements_journal"),
    path(
        "cash-disbursements-journal/pdf/",
        CashDisbursementsJournalPdfView.as_view(),
        name="cash_disbursements_journal_pdf",
    ),
    path("settings/", SettingsView.as_view(), name="settings"),
]
