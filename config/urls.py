from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import JsonResponse
from django.urls import include
from django.urls import path
from django.views.generic.base import TemplateView

from api import views as api_views
from config import __version__
from config.views import VersionView
from health_check.views import HealthCheckView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"workspaces", api_views.WorkspaceViewSet, basename="workspace")
router.register(r"memberships", api_views.MembershipViewSet, basename="membership")
router.register(r"form-factors", api_views.FormFactorViewSet, basename="formfactor")
router.register(r"oses", api_views.OSViewSet, basename="os")
router.register(r"applications", api_views.ApplicationViewSet, basename="application")
router.register(r"projects", api_views.ProjectViewSet, basename="project")
router.register(r"assets", api_views.AssetViewSet, basename="asset")
router.register(
    r"maintenance-tasks",
    api_views.MaintenanceTaskViewSet,
    basename="maintenancetask",
)
router.register(r"work-orders", api_views.WorkOrderViewSet, basename="workorder")
router.register(
    r"activities",
    api_views.ActivityInstanceViewSet,
    basename="activityinstance",
)


def version(request):
    return JsonResponse({"version": f"{__version__}"})


urlpatterns = [
    path(
        "",
        TemplateView.as_view(
            template_name="home.html",
            extra_context={"the_site_name": settings.THE_SITE_NAME},
        ),
        name="home",
    ),
    # Must come before the admin, which answers everything under its own path.
    path(f"{settings.ADMIN_URL}doc/", include("django.contrib.admindocs.urls")),
    path(settings.ADMIN_URL, admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("accounts/", include("django.contrib.auth.urls")),
    path("api/", include(router.urls)),
    path("apis/version/", version, name="version"),
    path("version.txt", VersionView.as_view()),
    path(
        "health/",
        # We only enable the Database check here. django-health-check 4.x also
        # ships Cache, DNS, Mail, and Storage checks, which we intentionally leave
        # off. The Django-Q2 worker is health-checked separately by
        # healthcheck-worker.sh (checks its `manage worker worker` process), not
        # via a health_check backend.
        HealthCheckView.as_view(
            checks=[
                "health_check.Database",
            ]
        ),
    ),
]

if settings.DEBUG:
    urlpatterns += [
        path("__reload__/", include("django_browser_reload.urls")),
    ]
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
