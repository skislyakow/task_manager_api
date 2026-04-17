from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from drf_spectacular.views import SpectacularRedocView

urlpatterns = [
    path('admin', admin.site.urls),
    path(
        'api/v1/auth/jwt/create/',
        TokenObtainPairView.as_view(),
        name='token_create'
    ),
    path(
        'api/v1/auth/jwt/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),
    path('api/v1/', include('tasks.urls')),
    path(
        'api/schema',
        SpectacularAPIView.as_view(),
        name='schema'
    ),
    path(
        'api/docs/',
        SpectacularSwaggerView.as_view(url_name='schema'),
        name='swagger-ui'
    ),
    path(
        'api/redoc/',
        SpectacularRedocView.as_view(url_name='schema'),
        name='redoc'
    ),
    path('', TemplateView.as_view(template_name='tasks/index.html'), name='home'),
]
