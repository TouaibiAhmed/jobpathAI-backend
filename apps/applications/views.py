# apps/applications/views.py
from rest_framework import viewsets, permissions
from .models import Application
from .serializers import ApplicationSerializer

class ApplicationViewSet(viewsets.ModelViewSet):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # ensure candidate user and snapshot match_score computed externally or via analysis service
        if not self.request.user.is_candidate():
            raise PermissionError("Only candidates can apply")
        candidate_profile = self.request.user.candidate_profile
        serializer.save(candidate=candidate_profile)
