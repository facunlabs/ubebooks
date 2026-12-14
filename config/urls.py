from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import HttpResponse
from django.urls import include, path
from django.views.generic import RedirectView, TemplateView
from health_check.views import HealthCheckView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("allauth.urls")),
    path("", RedirectView.as_view(pattern_name="home"), name="root"),
    path("dashboard/", include("apps.businesses.urls")),
    path("dashboard/", include("apps.books_of_accounts.urls")),
    path("dashboard/", include("apps.invoices.urls")),
    path(
        "robots.txt",
        TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
        name="robots_txt",
    ),
    # Health check
    path(
        "health-check/",
        HealthCheckView.as_view(checks=["health_check.Database", "health_check.Cache"]),
        name="health_check",
    ),
    path("healthz/", lambda _: HttpResponse(), name="healthz"),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
