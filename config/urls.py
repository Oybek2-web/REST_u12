from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

from accounts.views import LoginView, LogoutView, LoginWithJWT, RefreshTokenView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include([
        path('product/', include('product.urls')),
        path('api/auth/login/', LoginView.as_view()),
        path('api/auth/logout/', LogoutView.as_view()),
        path('api/token/', obtain_auth_token, name='api_token_auth'),
        path('api/jwt/', LoginWithJWT.as_view(), name='api'),
        path('api/refresh/', RefreshTokenView.as_view(), name='refresh')
    ]))
]