# apps/candidates/views.py
from rest_framework import viewsets, permissions
from .models import CandidateProfile
from .serializers import CandidateProfileSerializer
from apps.core.permissions import IsCandidate

class CandidateProfileViewSet(viewsets.ModelViewSet):
    queryset = CandidateProfile.objects.all()
    serializer_class = CandidateProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # candidate can only access their own profile; recruiters/admins may access others
        user = self.request.user
        if user.is_recruiter():
            return CandidateProfile.objects.all()
        return CandidateProfile.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
