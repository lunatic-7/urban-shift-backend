from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),

    # Keep your old functional-based auth URLs
    path("api/auth/", include("accounts.urls")),

    # JWT endpoints for token-based auth
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Property endpoints
    path("api/properties/", include("properties.urls")),
]
