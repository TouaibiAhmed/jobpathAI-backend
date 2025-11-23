# apps/jobs/views.py
from rest_framework import viewsets, permissions
from .models import JobOffer
from .serializers import JobOfferSerializer
from apps.core.permissions import IsRecruiter

class JobOfferViewSet(viewsets.ModelViewSet):
    queryset = JobOffer.objects.filter(is_active=True)
    serializer_class = JobOfferSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # only recruiters allowed to create; extra check
        if not (self.request.user.is_authenticated and self.request.user.is_recruiter()):
            raise PermissionError("Only recruiters can post jobs.")
        serializer.save(recruiter=self.request.user)

    def get_queryset(self):
        qs = JobOffer.objects.filter(is_active=True)
        # Add filtering/search via query params automatically via DRF filters
        return qs
