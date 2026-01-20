"""
URL configuration for app skeleton.

This module defines the main URL patterns for the skeleton application.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi



# Swagger/OpenAPI schema configuration
schema_view = get_schema_view(
    openapi.Info(
        title="Skeleton App API",
        default_version='v1',
        description="A minimal Django REST API skeleton",
        terms_of_service="https://www.example.com/policies/terms/",
        contact=openapi.Contact(email="api@skeleton-app.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

# Main URL patterns
urlpatterns = [
    # Admin interface
    path('admin/', admin.site.urls),

    # Health check (redirect to API endpoint)
    path('health/', lambda request: JsonResponse({'redirect': '/api/v1/core/health/'})),

    # API Documentation
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),

    # API v1 routes
    path('api/v1/core/', include('core.urls', namespace='core')),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

    # Add debug toolbar if installed
    if 'debug_toolbar' in settings.INSTALLED_APPS:
        import debug_toolbar
        urlpatterns = [
            path('__debug__/', include(debug_toolbar.urls)),
        ] + urlpatterns
