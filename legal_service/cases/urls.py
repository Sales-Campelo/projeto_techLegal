from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LegalCaseViewSet

router = DefaultRouter()
# Registra a rota automática para acessar os processos
router.register(r'processos', LegalCaseViewSet)

urlpatterns = [
    path('', include(router.urls)),
]