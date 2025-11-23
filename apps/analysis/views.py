# apps/analysis/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import CVAnalysis
from .serializers import CVAnalysisSerializer

class CVAnalysisViewSet(viewsets.ModelViewSet):
    queryset = CVAnalysis.objects.all()
    serializer_class = CVAnalysisSerializer
    permission_classes = [permissions.IsAuthenticated]
