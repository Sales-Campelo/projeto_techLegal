from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated 
from .models import LegalCase
from .serializers import LegalCaseSerializer

class LegalCaseViewSet(viewsets.ModelViewSet):
    # 1. Define de onde os dados vêm
    queryset = LegalCase.objects.all()
    # 2. Define qual tradutor usar
    serializer_class = LegalCaseSerializer

    permission_classes = [IsAuthenticated]