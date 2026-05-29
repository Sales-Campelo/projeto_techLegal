"""
URL configuration for legal_service project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# 1. Importamos as views prontas da biblioteca que geram os tokens
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('cases.urls')),
    path('api-auth/', include('rest_framework.urls')), 
    
    # 2. Rota para gerar o Token (o equivalente ao Login para o Vue/React Native)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # 3. Rota para renovar o Token quando ele expirar (segurança extra)
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]